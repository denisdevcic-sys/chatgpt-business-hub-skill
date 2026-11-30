# Technical audit: website access, entity consistency, schema

Used in Phase A (website access), Phase B (entity consistency) and Phase D (schema per model).

## Contents
1. Website access audit (Phase A)
2. Entity consistency audit (Phase B)
3. Schema checklist by business model (Phase D)

## 1. Website access audit

Start from the Business Hub Overview "Website access" status. It is the only direct signal of whether OpenAI could read the site.

| Status on Overview | Meaning (practitioner reading) | Action |
|---|---|---|
| Access confirmed (+date) | OpenAI read the site | Record date. Still run checks below once. |
| Couldn't read website | Tried and failed | Diagnose with steps 1-5 |
| Access blocked | Site refused | robots.txt and firewall first |
| Not read yet / Check requested / Checking | Pending | Wait; re-check in 48 h |
| No website | No URL on profile | Add website in Contact |

Diagnosis steps:
1. robots.txt loads (200, or a clean 404). A 5xx, timeout, redirect loop or firewall challenge on /robots.txt = `robots_unreachable`.
2. robots.txt rules for `OAI-SearchBot`, `GPTBot`, `ChatGPT-User`, and the `User-agent: *` group. A blanket `Disallow: /` under `*` blocks every bot without its own group = `robots_blocked`.
3. Firewall / CDN / security plugin. Detect first, then fix: `imunify-bot-check` in page markup or links = Imunify360 (common on Plesk and cPanel hosting, `x-powered-by: PleskLin`); `wordfence` in markup or a past crawl that needed whitelisting = Wordfence; `cf-chl`/`__cf_bm` = Cloudflare; `sucuri` = Sucuri. Check the client's earlier technical audits too. A detected firewall with no Website access status yet is still a P1 ticket: the status, not our crawl, is the proof.
   What to check per platform: Cloudflare (Bot Fight Mode, Super Bot Fight Mode, "Block AI bots" toggle, WAF custom rules), Wordfence or Sucuri (rate limiting, country blocking), hosting-level bot protection (Imunify360). Allow the published IP ranges: `https://openai.com/searchbot.json`, `https://openai.com/chatgpt-user.json` and, if the client allows training, `https://openai.com/gptbot.json`. Cloudflare's verified-bot list may already allow them; confirm the AI-bot block toggle is off for OAI-SearchBot.
4. Homepage fetch: under 3 redirects, no login, no content-blocking cookie wall. EU consent banners are fine if the page text is in the HTML behind them; a wall that withholds content until consent = `fetch_failed` risk.
5. JS dependency: compare Apify 3.5 (raw HTTP) vs 3.1 (browser) output. Facts present only in the browser crawl (prices, addresses, hours rendered by JS widgets, policies inside JS tabs or accordions loaded on click) are at risk.

Recommended robots.txt (profile-only client, training opt-out chosen):

```
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Disallow: /
```

If the client connects a product feed, the Businesses in ChatGPT Terms require letting OpenAI's crawlers and agents access the site and void text-and-data-mining opt-outs. Do not ship a GPTBot block for a feed client without the client's written decision (platform-facts.md section 9). It is also undocumented which crawler runs the Hub's website access check; if the status shows blocked while only GPTBot is disallowed, record it in the run notes.

After changes: robots.txt takes about 24 hours to affect search. Then request a re-check on Overview if offered (there is a cooldown; fix first, request once).

Output for the pack: a table "Check / Result / Evidence / Fix owner (client dev, agency, hosting)". Use "Not checked - [reason]" rather than guessing. Every fix owned by a developer becomes a ticket in the Developer Brief (dev-brief-template.md).

## 2. Entity consistency audit

Compare four sources of truth, field by field:
1. Website (header, footer, About, Contact, policy pages, impressum/company info).
2. Website structured data (JSON-LD from saved HTML, if available).
3. Google Business Profile.
4. Business Hub (current profile from the Overview screenshot) and the planned Phase C values.
Also compare to the legal record used for Persona (name, address, OIB) because a mismatch there can fail verification.

Fields: legal name, brand name, street + unit, postal code, city, country, phone, email, website URL, hours, time zone, category, what is sold (offer list), audience, served regions, price points/ranges, shipping terms, return terms, social profile URLs.

Mismatch severity:
- CRITICAL (fix on site/GBP before entering Business Hub): phone, address, website URL, hours, return window, shipping regions, prices.
- MAJOR (fix within 2 weeks): category wording, audience, offer list, brand name formatting.
- MINOR (log): punctuation, abbreviations ("d.o.o." vs "doo"), phone spacing.

Also check, because they surfaced in the pilot and are easy to miss:
- Placeholder links from the theme: `mailto:...@example.com`, `tel:` with a demo number, "Term of Use" links pointing to the homepage. A wrong contact link on the source counts as CRITICAL, but only after you confirm it on the rendered live page (Playwright: the element's `href` and text). Crawl markdown can pair a link text with the wrong target; in the pilot this produced a false "broken email link" that reached the client draft.
- Facts present in schema and GBP but absent from visible page text (typically opening hours). The Hub can still be entered from schema + GBP when they agree, so this is MAJOR, not blocking; fix within 2 weeks.
- Two different social URLs for the same network (header vs contact block vs schema sameAs).
- The same figure stated differently on two pages of the site (years, team size).
- Claims with a stale year ("last year, 2023, we...").

Common Croatian-market issues to look for: different phone in footer vs Contact page (mobile vs landline); "Radno vrijeme" in footer differs from GBP; summer/seasonal hours not reflected; company address (sjedište) shown instead of showroom address; prices shown with and without PDV; policies only in a PDF "Opći uvjeti"; English and Croatian pages stating different terms.

Rule: fix at the source (website, GBP) and make Business Hub match the fixed source. Never "fix" a fact only in Business Hub.

Output for the pack: table "Field / Website / Schema / GBP / Hub now / Hub planned / Severity / Action". Website and schema fixes go to the Developer Brief; GBP fixes are agency or client tasks.

## 3. Schema checklist by business model

Only recommend markup that matches visible page content. JSON-LD must state the same NAP, hours and policies as the page and the profile.

ALL models:
- `Organization` (or the most specific subtype) on the homepage or About: name, legalName, url, logo, email, telephone, address, `sameAs` (GBP URL, LinkedIn, Facebook, Instagram, sudreg/Crunchbase/Wikidata if they exist). `vatID` or `taxID` optional.
- `WebSite` with the canonical URL.

E-commerce:
- `Product` + `Offer` on product pages: price, priceCurrency, availability, url, gtin/mpn where real.
- `MerchantReturnPolicy` (returnPolicyCategory, merchantReturnDays, returnFees, returnMethod, applicableCountry) and `OfferShippingDetails` (shippingRate, shippingDestination, deliveryTime), either per Offer or at Organization level (`hasMerchantReturnPolicy`, `hasShippingService` where supported).
- `BreadcrumbList`. Values must match the feed and the Phase C policy summaries.

B2B:
- `Organization` with `areaServed`, `knowsAbout` only if true.
- `Service` per core service page (serviceType, provider, areaServed, offers with priceSpecification if public).
- `SoftwareApplication` for SaaS (applicationCategory, operatingSystem, offers with price or priceSpecification if public).
- `FAQPage` only where a visible FAQ exists (rich results are limited, but the Q&A text helps machine reading).

Lead gen / local:
- `LocalBusiness` with the most specific subtype (e.g. `MedicalClinic`, `Dentist`, `HomeAndConstructionBusiness`, `FurnitureStore`, `LodgingBusiness`): address, geo (`GeoCoordinates`), telephone, `openingHoursSpecification`, `areaServed`, `hasMap`.
- `Service` for core services with `areaServed`.
- One `LocalBusiness` per location page for multi-location businesses.

Output for the pack: "Schema type / Present? / Matches profile? / Fix" per page template (home, about, contact, service or product template, policy page). Snippets for the fixes live in dev-brief-template.md section 4; do not duplicate them in the pack.
