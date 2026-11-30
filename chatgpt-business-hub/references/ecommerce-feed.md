# Phase D (E-commerce): product feed

Spec verified 2026-11-24 against the Stable product feed schema. Re-check if older than 45 days.

## Contents
1. Market gate: upload now or prepare ready-to-launch
2. Route A: Shopify
3. Route B: other platforms (WooCommerce, BigCommerce, Magento, custom)
4. Field rules (required, geo, variants, optional)
5. Google Merchant Center mapping
6. Post-upload QA in the Issues tab
7. Ongoing feed hygiene

## 1. Market gate: upload now or prepare ready-to-launch

Treat this like Google Merchant Center in a country where Shopping ads are not live yet: build and maintain a valid feed now, so the client can switch it on the day the market opens. The difference: do not upload a feed that would be shown to the wrong shoppers.

Why: the standard OpenAI-format upload currently targets US shoppers, and other countries and currencies work only after OpenAI confirms them. Uploading a Croatian EUR feed today would present products to a market the client may not ship to, which conflicts with OpenAI's Commerce policies on misrepresenting availability, and gains nothing.

Decision steps:
1. In Business Hub > Products, open the countries/currencies picker and screenshot what it offers. This is the authority, not the docs.
2. Client's real market offered (e.g. HR / EU / EUR): UPLOAD route. Go to section 2 or 3.
3. Not offered, client does not sell to the US: READY-TO-LAUNCH route:
   - Build the feed from the live source (Shopify connection prepared, or the WooCommerce/GMC plugin output converted), never a hand-made file, so it stays current.
   - Set `target_countries` to the countries the shipping page really lists and `store_country` to the client's country.
   - Run `validate_feed.py` until it has no errors; fix data problems at the source. Most of these fixes (plain-text descriptions, real brands, GTINs, stable IDs, variant structure) also improve GMC and on-site SEO, so the work is not wasted.
   - Host the feed at a stable HTTPS URL refreshed daily (DEV-FEED ticket in the Developer Brief).
   - Status in the pack: "Feed ready - waiting for market". Re-check the picker at the quarterly review; when the market appears, re-validate against the then-current spec and upload.
4. Client sells to the US with real USD prices and US shipping/returns published: a US-targeted upload is possible; confirm with the client first.
5. Before any upload: the client's written acceptance of the product-feed clause in the Terms (crawler access required; text-and-data-mining opt-outs void).

The Stable schema is the supported upload path "for the foreseeable future" per OpenAI, but a Draft schema exists. Generating the feed from the shop rather than by hand keeps a schema change cheap.

Shopify stores: whether Shopify-catalog products surface in ChatGPT outside the US is not documented (UNVERIFIED). Prepare the connection, check what Business Hub shows after connecting, and report it in the internal run notes.

## 2. Route A: Shopify

Checklist:
- Connect from Business Hub (Products) or the ChatGPT app in Shopify admin. Use the Shopify account that owns the store; the agency may need the client to approve app permissions.
- Confirm which products are eligible/synced (unpublished, draft or restricted products do not appear).
- Product data quality still matters: titles with variant details, plain-text descriptions, correct inventory tracking, a real brand (vendor) value, primary image per variant.
- If a draft Business Agent appears (US-eligible stores only), do not publish it before the agent module is completed.
- Spot-check 10 products: price and availability in Hub/ChatGPT vs the live product page.

## 3. Route B: other platforms

1. Get the source: the GMC feed URL the store already produces (WooCommerce: "Product Feed PRO", "CTX Feed", Google Listings & Ads; Magento/BigCommerce native or extension feeds) or a CSV export.
2. Convert: `python3 scripts/convert_gmc_feed.py SOURCE --seller-name "Store name" --target-countries HR,SI,AT --store-country HR --out openai_feed` (target countries = where the shipping page says they ship)
3. Validate: `python3 scripts/validate_feed.py openai_feed.jsonl --report feed_qa.md`. Fix every ERROR at the source (shop admin or feed plugin), not by hand-editing the output.
4. Choose delivery: hosted HTTPS URL (preferred when price or stock changes daily; the feed plugin regenerates it), SFTP (large catalogs; full snapshots at least daily), manual CSV upload (small, stable catalogs only).
5. Pilot with about 100 items, check Upload history and Issues, then the full catalog.

## 4. Field rules

Required (every row, real values, no placeholders):

| Field | Rule |
|---|---|
| item_id | Stable, unique per item or variant, keep as text (leading zeros), max 100 chars, never reused for a different item |
| title | Product name including the variant; aim at most 150 chars |
| description | Factual plain text, no HTML; aim at most 5,000 chars |
| url | Public product page with the variant preselected when possible; stable; no UTMs |
| brand | Brand as shown on the product page |
| seller_name | Name of the seller supplying the offer |
| image_url | Direct public JPEG/PNG of this variant |
| availability | exactly `in_stock`, `out_of_stock`, `pre_order`, `backorder` or `unknown`. Empty or other values reject the row |
| price | `79.99 EUR`: decimal point, one space, uppercase ISO 4217 code, no thousands separator, positive, no more decimals than the currency allows |

Required geo fields (Stable spec): `target_countries` (JSON array of uppercase ISO alpha-2, e.g. `["US"]`) and `store_country` (e.g. `"HR"`). Standard uploads use US regardless.

Variants: one row per purchasable variant; distinct `item_id`; shared `group_id` that differs from every item_id; `listing_has_variations=true` on every variant row; `variant_dict` object with consistent option names across the group (`{"color":"Black","size":"L"}`). Each row has its own price, availability, url, image. Never put the price in `offer_id`.

Optional fields worth filling when the data is real: `sale_price` (lower than price, same currency), `gtin` (valid check digit, no spaces), `mpn`, `condition` (always set for used/refurbished), `product_category` (`A > B > C`), `additional_image_urls`, `dimensions`, `weight` + `item_weight_unit`, `accepts_returns` + `return_deadline_in_days` + `return_policy` URL (must match the returns page), `review_count` + `star_rating` (product reviews only, same population).

Empty values: omit or leave the cell empty. Never write `null`, `n/a`, `unknown` (except availability). Empty does not mean zero or false.

Discontinued items: set `is_eligible_search=false` (takes effect at the next processed snapshot). Omitted items linger up to 14 days.

## 5. Google Merchant Center mapping

| GMC column | OpenAI field | Note |
|---|---|---|
| id | item_id | Accepted alias, but prefer renaming |
| item_group_id | group_id | Accepted alias |
| title | title | Same |
| description | description | Strip HTML |
| link | url | Google format only if OpenAI confirms it for your feed; otherwise rename |
| image_link | image_url | Same caveat |
| additional_image_link | additional_image_urls | Comma-separated list |
| availability (`in stock`) | availability (`in_stock`) | Value format differs, must convert |
| price, sale_price | price, sale_price | Check decimal comma (`59,90 EUR` is invalid) |
| brand, gtin, mpn, condition, color, size, material, gender, age_group | same | Build `variant_dict` from color/size/material/pattern for grouped items |
| product_type | product_category | Use `>` separators |
| (none) | seller_name | Must be added; GMC has no per-row seller field |
| shipping, tax | not mapped | OpenAI shipping fields need feed-specific setup; leave out |

`convert_gmc_feed.py` applies this table and flags anything it could not convert safely.

## 6. Post-upload QA in the Issues tab

1. Products > Upload history: confirm the upload processed.
2. Products > Issues: export or screenshot every rejected row; group by error type; fix at source; re-upload or wait for the next hosted fetch.
3. Spot-check 5-10 accepted rows anyway: OpenAI notes that format guidance is not a guarantee every invalid value is rejected.
4. Compare 5 products' price and stock in the feed vs the live page on the same day.
5. Record in the Change Log: date, feed URL/method, row count, rejected count.

Output for the pack: "Feed readiness" table (route, market picker result, validator summary, top error types, owner, status: Uploaded / Ready - waiting for market / Not started).

## 7. Ongoing feed hygiene

- Hosted URL or SFTP refresh at least daily; reuse the same file names.
- Update price and availability when a sale starts or ends; dates in the feed do not schedule changes.
- Keep item_id, group_id, offer_id stable through price, title and image changes.
- Re-run the validator after any feed plugin update or theme migration.
