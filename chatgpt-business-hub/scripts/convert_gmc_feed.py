#!/usr/bin/env python3
"""Convert a Google Merchant Center feed (CSV, TSV or RSS/XML with g: namespace) into the
OpenAI Stable product feed format (JSONL and CSV) for ChatGPT Business Hub.

Typical source: the GMC feed a WooCommerce / BigCommerce / Magento plugin already produces.
Never invents values: anything missing stays empty and shows up in validate_feed.py.

Usage:
  python3 convert_gmc_feed.py gmc_feed.xml --seller-name "Example d.o.o." --out openai_feed
  python3 convert_gmc_feed.py gmc_feed.tsv --seller-name "Example d.o.o." --target-countries HR,SI,AT --store-country HR

Set --target-countries to the countries the store really ships to (from the shipping page).
For a non-US store this builds a ready-to-launch feed: valid now, uploaded once Business Hub
offers that market.

Writes <out>.jsonl and <out>.csv, then run:
  python3 validate_feed.py <out>.jsonl
"""
import argparse
import csv
import html
import io
import json
import re
import sys
import xml.etree.ElementTree as ET

AVAIL_MAP = {"in stock": "in_stock", "in_stock": "in_stock", "instock": "in_stock",
             "out of stock": "out_of_stock", "out_of_stock": "out_of_stock", "outofstock": "out_of_stock",
             "preorder": "pre_order", "pre_order": "pre_order", "pre-order": "pre_order",
             "backorder": "backorder", "back order": "backorder", "onbackorder": "backorder"}
VARIANT_KEYS = ["color", "size", "material", "pattern", "age_group", "gender"]
COPY = ["title", "brand", "gtin", "mpn", "condition", "color", "size", "material", "gender", "age_group"]
G_NS = "{http://base.google.com/ns/1.0}"


def strip_html(s):
    s = re.sub(r"<\s*br\s*/?>|</p>|</li>", " ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip()


def norm_price(p, flags, ref):
    p = (p or "").strip()
    if not p:
        return ""
    m = re.match(r"^([\d.,\s]+)\s*([A-Za-z]{3})$", p)
    if not m:
        flags.append(f"{ref}: price '{p}' not understood - left as-is")
        return p
    num, cur = m.group(1).replace(" ", ""), m.group(2).upper()
    if "," in num:
        flags.append(f"{ref}: price '{p}' uses a comma - verify the decimal separator manually; left as-is")
        return p
    return f"{num} {cur}"


def read_source(path):
    with open(path, "rb") as f:
        data = f.read()
    text = data.decode("utf-8-sig")
    if text.lstrip().startswith("<"):
        root = ET.fromstring(text)
        rows = []
        atom = "{http://www.w3.org/2005/Atom}entry"
        items = list(root.iter("item")) or list(root.iter(atom))
        for item in items:
            row = {}
            for child in item:
                tag = child.tag.replace(G_NS, "").split("}")[-1]
                val = (child.text or "").strip()
                if tag == "additional_image_link":
                    row.setdefault(tag, []).append(val)
                elif tag in ("shipping", "tax"):
                    continue
                else:
                    row[tag] = val
            if isinstance(row.get("additional_image_link"), list):
                row["additional_image_link"] = ",".join(row["additional_image_link"])
            rows.append(row)
        return rows
    delim = "\t" if path.endswith(".tsv") or text.split("\n", 1)[0].count("\t") > text.split("\n", 1)[0].count(",") else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    def key(k):
        k = (k or "").strip().lower().replace(" ", "_")
        return k[2:] if k.startswith("g:") else k
    return [{key(k): (v or "").strip() for k, v in r.items()} for r in reader]


def convert(rows, seller_name, target_countries, store_country):
    out, flags = [], []
    for i, r in enumerate(rows, 1):
        ref = f"row {i} ({r.get('id', '?')})"
        o = {"item_id": r.get("id", "")}
        for k in COPY:
            if r.get(k):
                o[k] = r[k]
        o["description"] = strip_html(r.get("description", ""))
        o["url"] = r.get("link", "")
        o["image_url"] = r.get("image_link", "")
        if r.get("additional_image_link"):
            o["additional_image_urls"] = [u.strip() for u in r["additional_image_link"].split(",") if u.strip()]
        o["seller_name"] = seller_name
        av = AVAIL_MAP.get((r.get("availability") or "").strip().lower())
        if av:
            o["availability"] = av
        else:
            o["availability"] = ""
            flags.append(f"{ref}: availability '{r.get('availability', '')}' not mapped - left empty (row will be rejected)")
        o["price"] = norm_price(r.get("price"), flags, ref)
        if r.get("sale_price"):
            o["sale_price"] = norm_price(r.get("sale_price"), flags, ref)
        if r.get("product_type"):
            o["product_category"] = re.sub(r"\s*>\s*", " > ", r["product_type"])
        gid = r.get("item_group_id", "")
        if gid:
            vd = {k: r[k] for k in VARIANT_KEYS if r.get(k)}
            o["group_id"] = gid
            if gid != o["item_id"] and vd:
                o["listing_has_variations"] = True
                o["variant_dict"] = vd
            elif gid != o["item_id"]:
                flags.append(f"{ref}: has item_group_id but no color/size/material/pattern to build variant_dict")
        o["target_countries"] = target_countries
        o["store_country"] = store_country
        # Drop empty optional values; keep required ones (even empty) so the validator reports them.
        required = {"item_id", "title", "description", "url", "brand", "seller_name", "image_url", "availability", "price"}
        out.append({k: v for k, v in o.items() if k in required or v not in ("", None, [])})
    return out, flags


def write(out, base):
    with open(base + ".jsonl", "w", encoding="utf-8") as f:
        for o in out:
            f.write(json.dumps(o, ensure_ascii=False) + "\n")
    cols = []
    for o in out:
        for k in o:
            if k not in cols:
                cols.append(k)
    with open(base + ".csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        for o in out:
            row = {}
            for k, v in o.items():
                if isinstance(v, bool):
                    row[k] = "true" if v else "false"
                elif isinstance(v, dict):
                    row[k] = json.dumps(v, ensure_ascii=False)
                elif isinstance(v, list):
                    row[k] = json.dumps(v, ensure_ascii=False) if k == "target_countries" else ",".join(v)
                else:
                    row[k] = v
            w.writerow(row)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("source")
    ap.add_argument("--seller-name", required=True, help="Official merchant / store name (seller_name on every row)")
    ap.add_argument("--target-countries", default="US", help="Comma-separated ISO codes the store really ships to. Standard uploads currently use US regardless.")
    ap.add_argument("--store-country", default="US", help="ISO code of the seller's store. Standard uploads use US regardless.")
    ap.add_argument("--out", default="openai_feed")
    a = ap.parse_args()
    rows = read_source(a.source)
    out, flags = convert(rows, a.seller_name, [c.strip().upper() for c in a.target_countries.split(",")], a.store_country.upper())
    write(out, a.out)
    print(f"Converted {len(out)} rows -> {a.out}.jsonl and {a.out}.csv")
    if flags:
        print(f"\n{len(flags)} conversion flags:")
        for fl in flags[:50]:
            print("  - " + fl)
    print(f"\nNext: python3 validate_feed.py {a.out}.jsonl")
    return 0


if __name__ == "__main__":
    sys.exit(main())
