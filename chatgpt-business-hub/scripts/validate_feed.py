#!/usr/bin/env python3
"""Pre-upload QA for a ChatGPT Business Hub product feed (OpenAI Stable file-upload spec).

Checks the rows that get rejected or silently ignored after upload, so the Issues tab in
Business Hub starts near zero. It does NOT replace the Issues tab: OpenAI states that format
guidance is not a guarantee that every invalid value is rejected at upload, so still
spot-check rows after processing.

Supports .csv, .tsv, .jsonl (and .csv.gz / .tsv.gz / .jsonl.gz).
Identifiers are read as text, so leading zeros survive.

Usage:
  python3 validate_feed.py feed.csv
  python3 validate_feed.py feed.jsonl --report report.md --max-examples 5

Exit code 0 = no ERROR rows, 1 = at least one ERROR.
Spec verified 2026-11-24: https://developers.openai.com/commerce/specs/file-upload/products
"""
import argparse
import collections
import csv
import gzip
import io
import json
import re
import sys

REQUIRED = ["item_id", "title", "description", "url", "brand", "seller_name",
            "image_url", "availability", "price"]
GEO_REQUIRED = ["target_countries", "store_country"]
AVAILABILITY = {"in_stock", "out_of_stock", "pre_order", "backorder", "unknown"}
# Named in the spec as invalid placeholders (ERROR):
PLACEHOLDERS = {"null", "n/a", "unknown"}
# Common export junk, not named in the spec but almost always wrong (WARN):
SOFT_PLACEHOLDERS = {"none", "na", "-", "tbd", "undefined", "nan"}
# Aliases the Stable spec still accepts, and what they map to.
ALIASES = {"id": "item_id", "sku": "item_id", "item_group_id": "group_id",
           "enable_search": "is_eligible_search", "enable_checkout": "is_eligible_checkout",
           "is_eligible_ads": "is_ads_eligible", "return_window": "return_deadline_in_days"}
# Google Merchant Center column names: only accepted if OpenAI confirms Google-compatible
# processing for the registered feed. Otherwise convert with convert_gmc_feed.py.
GOOGLE_ONLY = {"link": "url", "image_link": "image_url", "additional_image_link": "additional_image_urls",
               "product_type": "product_category"}
MONEY = re.compile(r"^(\d+)(?:\.(\d+))? ([A-Z]{3})$")
ZERO_DECIMAL = {"JPY", "KRW", "HUF", "ISK", "CLP", "VND"}
BOOL_FIELDS = {"is_eligible_search", "is_eligible_checkout", "listing_has_variations",
               "accepts_returns", "is_ads_eligible", "accepts_exchanges", "is_digital"}
HTML_TAG = re.compile(r"<\s*/?\s*[a-zA-Z][^>]*>")


def open_text(path):
    raw = gzip.open(path, "rb") if path.endswith(".gz") else open(path, "rb")
    data = raw.read()
    raw.close()
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        sys.exit("ERROR: file is not valid UTF-8. Re-export as UTF-8 before upload.")


def read_rows(path):
    text = open_text(path)
    base = path[:-3] if path.endswith(".gz") else path
    if base.endswith(".jsonl") or base.endswith(".json"):
        rows = []
        for n, line in enumerate(text.splitlines(), 1):
            if not line.strip():
                continue
            try:
                obj = json.loads(line)
            except json.JSONDecodeError as e:
                rows.append({"__parse_error__": f"line {n}: {e}"})
                continue
            rows.append({k: v for k, v in obj.items()})
        return rows, "jsonl"
    delim = "\t" if base.endswith(".tsv") else ","
    reader = csv.DictReader(io.StringIO(text), delimiter=delim)
    rows = [dict(r) for r in reader]
    return rows, ("tsv" if delim == "\t" else "csv")


def as_str(v):
    if v is None:
        return ""
    if isinstance(v, (dict, list)):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v).strip()


def money_ok(value):
    m = MONEY.match(value)
    if not m:
        return False, None, None
    amount = float(f"{m.group(1)}.{m.group(2) or '0'}")
    cur = m.group(3)
    decimals = len(m.group(2) or "")
    if cur in ZERO_DECIMAL and decimals > 0:
        return False, amount, cur
    if cur not in ZERO_DECIMAL and decimals > 2:
        return False, amount, cur
    return amount > 0, amount, cur


def gtin_ok(g):
    if not re.fullmatch(r"\d{8}|\d{12}|\d{13}|\d{14}", g):
        return False
    digits = [int(c) for c in g]
    check = digits[-1]
    body = digits[:-1][::-1]
    total = sum(d * (3 if i % 2 == 0 else 1) for i, d in enumerate(body))
    return (10 - total % 10) % 10 == check


def url_ok(u):
    return bool(re.match(r"^https?://[^\s/$.?#][^\s]*$", u))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("feed")
    ap.add_argument("--report", help="Write a markdown report to this path")
    ap.add_argument("--max-examples", type=int, default=5)
    ap.add_argument("--google-format-confirmed", action="store_true",
                    help="Only if OpenAI has confirmed Google-compatible processing for this registered feed")
    a = ap.parse_args()

    rows, fmt = read_rows(a.feed)
    errors = collections.defaultdict(list)   # rule -> [row refs]
    warns = collections.defaultdict(list)
    notes = []
    if not rows:
        print("ERROR: no rows found")
        return 1

    cols = set()
    for r in rows:
        cols.update(k for k in r.keys() if k)
    present_aliases = {c: ALIASES[c] for c in cols if c in ALIASES}
    google_cols = {c: GOOGLE_ONLY[c] for c in cols if c in GOOGLE_ONLY}
    if google_cols:
        notes.append("Google Merchant Center column names found " + str(sorted(google_cols)) +
                     ". OpenAI only reads these if it has confirmed Google-compatible processing for "
                     "your registered feed, so they are treated as missing OpenAI fields here. Convert with "
                     "convert_gmc_feed.py, or re-run with --google-format-confirmed if OpenAI confirmed it.")
    if present_aliases:
        notes.append("Legacy alias columns accepted by the Stable spec: " +
                     ", ".join(f"{k} -> {v}" for k, v in sorted(present_aliases.items())) +
                     ". Send only one name per value.")
    for geo in GEO_REQUIRED:
        if geo not in cols:
            warns[f"Missing column `{geo}` (required in Stable spec; standard uploads currently "
                  f"use US regardless)"].append("all rows")

    def get(r, field):
        if field in r:
            return as_str(r.get(field))
        for alias, target in ALIASES.items():
            if target == field and alias in r:
                return as_str(r.get(alias))
        if a.google_format_confirmed:
            for g, target in GOOGLE_ONLY.items():
                if target == field and g in r:
                    return as_str(r.get(g))
        return ""

    seen_ids = collections.Counter()
    groups = collections.defaultdict(list)
    currencies = collections.Counter()
    for idx, r in enumerate(rows, 1):
        if "__parse_error__" in r:
            errors["JSON parse error"].append(r["__parse_error__"])
            continue
        rid = get(r, "item_id") or f"row {idx}"
        ref = f"row {idx} ({rid})"
        for f in REQUIRED:
            v = get(r, f)
            if not v:
                errors[f"Missing required `{f}`"].append(ref)
            elif v.lower() in PLACEHOLDERS and not (f == "availability" and v == "unknown"):
                errors[f"Placeholder value in required `{f}` ('{v}')"].append(ref)
            elif v.lower() in SOFT_PLACEHOLDERS:
                warns[f"Suspicious value in required `{f}` ('{v}')"].append(ref)
        # optional placeholders
        for k, v in r.items():
            if k in REQUIRED or k is None:
                continue
            s = as_str(v)
            if s.lower() in PLACEHOLDERS:
                errors[f"Placeholder string in optional `{k}` - leave empty or omit"].append(ref)
            elif s.lower() in SOFT_PLACEHOLDERS:
                warns[f"Suspicious value in optional `{k}` ('{s}') - leave empty if unknown"].append(ref)
        item_id = get(r, "item_id")
        if item_id:
            seen_ids[item_id] += 1
            if len(item_id) > 100:
                warns["`item_id` longer than 100 characters"].append(ref)
        av = get(r, "availability")
        if av and av not in AVAILABILITY:
            errors["Invalid `availability` (must be in_stock, out_of_stock, pre_order, backorder, unknown)"].append(f"{ref}: '{av}'")
        if av == "unknown":
            warns["`availability` = unknown (valid, but does not assert stock)"].append(ref)
        price = get(r, "price")
        if price:
            ok, amount, cur = money_ok(price)
            if not ok:
                errors["Bad `price` format (use '79.99 EUR': decimal point, space, ISO code, no thousands separator, > 0)"].append(f"{ref}: '{price}'")
            else:
                currencies[cur] += 1
                sp = get(r, "sale_price")
                if sp:
                    sok, samount, scur = money_ok(sp)
                    if not sok:
                        errors["Bad `sale_price` format"].append(f"{ref}: '{sp}'")
                    elif scur != cur or samount >= amount:
                        warns["`sale_price` not used (must be lower than price, same currency)"].append(f"{ref}: {sp} vs {price}")
        title = get(r, "title")
        if title and len(title) > 150:
            warns["`title` over 150 characters"].append(f"{ref}: {len(title)}")
        desc = get(r, "description")
        if desc:
            if len(desc) > 5000:
                warns["`description` over 5,000 characters"].append(f"{ref}: {len(desc)}")
            if HTML_TAG.search(desc):
                errors["HTML tags in `description` (plain text only)"].append(ref)
        for uf in ("url", "image_url", "seller_url", "return_policy"):
            u = get(r, uf)
            if u and not url_ok(u):
                errors[f"`{uf}` is not an absolute http(s) URL"].append(f"{ref}: '{u[:80]}'")
            elif u and u.startswith("http://"):
                warns[f"`{uf}` uses http, prefer https"].append(ref)
            if u and re.search(r"[?&]utm_", u):
                warns[f"`{uf}` carries UTM parameters - keep product URLs canonical and stable"].append(ref)
        for bf in BOOL_FIELDS:
            if bf in r:
                v = as_str(r[bf])
                if v and v not in ("true", "false"):
                    errors[f"`{bf}` must be lowercase true/false"].append(f"{ref}: '{v}'")
        g = get(r, "gtin")
        if g and not gtin_ok(g):
            errors["Invalid `gtin` (8/12/13/14 digits with valid check digit, no spaces)"].append(f"{ref}: '{g}'")
        tc = get(r, "target_countries")
        if tc:
            try:
                tcl = json.loads(tc) if tc.startswith("[") else [x.strip() for x in tc.split(",")]
                if any(not re.fullmatch(r"[A-Z]{2}", c) for c in tcl):
                    errors["`target_countries` must be uppercase ISO alpha-2 codes"].append(f"{ref}: {tc}")
                elif any(c not in ("US", "CA", "MX") for c in tcl):
                    warns["`target_countries` outside US/CA/MX - fine for a ready-to-launch feed; only used once OpenAI offers that market"].append(f"{ref}: {tc}")
            except json.JSONDecodeError:
                errors["`target_countries` is not valid JSON array"].append(f"{ref}: {tc}")
        # variants
        gid = get(r, "group_id")
        lhv = as_str(r.get("listing_has_variations", ""))
        vd = r.get("variant_dict", "")
        if gid:
            groups[gid].append((idx, item_id, lhv, vd))
            if gid == item_id and lhv == "true":
                errors["`group_id` equals `item_id` on a variant row (must differ)"].append(ref)
        if lhv == "true":
            if not gid:
                errors["`listing_has_variations=true` without `group_id`"].append(ref)
            vds = as_str(vd)
            if not vds:
                errors["Variant row without `variant_dict`"].append(ref)
            else:
                try:
                    obj = vd if isinstance(vd, dict) else json.loads(vds)
                    if not isinstance(obj, dict) or not obj or any(not str(k).strip() or not str(v).strip() for k, v in obj.items()):
                        errors["`variant_dict` must be a non-empty object of non-empty strings"].append(ref)
                except json.JSONDecodeError:
                    errors["`variant_dict` is not valid JSON"].append(f"{ref}: {vds[:60]}")
        oid = get(r, "offer_id")
        if oid and price and re.search(re.escape(price.split()[0]), oid):
            warns["`offer_id` appears to contain the price (spec: never include price in offer ID)"].append(ref)

    for iid, c in seen_ids.items():
        if c > 1:
            errors["Duplicate `item_id`"].append(f"'{iid}' x{c}")
    for gid, members in groups.items():
        if len(members) > 1 and any(m[2] != "true" for m in members):
            warns["Rows share a `group_id` but not all set `listing_has_variations=true`"].append(gid)
    if len(currencies) > 1:
        warns["Mixed currencies in one feed"].append(str(dict(currencies)))
    if currencies and set(currencies) - {"USD"}:
        notes.append(f"Currencies found: {dict(currencies)}. The standard upload currently targets the US; "
                     "check the countries/currencies picker in Business Hub > Products. If the client's market is not offered, "
                     "keep this feed valid and hosted, and upload once it is (ready-to-launch).")

    err_rows = sum(len(v) for v in errors.values())
    lines = [f"# Feed QA report: {a.feed}", "",
             f"- Format: {fmt}", f"- Rows: {len(rows)}", f"- Columns: {len(cols)}",
             f"- ERROR findings: {err_rows}", f"- WARN findings: {sum(len(v) for v in warns.values())}",
             f"- Result: {'FAIL - fix errors before upload' if errors else 'PASS (still spot-check 5-10 rows in the Issues tab after processing)'}",
             ""]
    if notes:
        lines += ["## Notes", ""] + [f"- {n}" for n in notes] + [""]
    for title, bucket in (("Errors (rows will be rejected or fields ignored)", errors), ("Warnings", warns)):
        if bucket:
            lines += [f"## {title}", ""]
            for rule, refs in sorted(bucket.items(), key=lambda x: -len(x[1])):
                ex = "; ".join(refs[:a.max_examples]) + (" ..." if len(refs) > a.max_examples else "")
                lines.append(f"- **{rule}** ({len(refs)}): {ex}")
            lines.append("")
    out = "\n".join(lines)
    print(out)
    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            f.write(out)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
