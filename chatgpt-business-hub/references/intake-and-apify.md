# Intake checklist and Apify data collection

Use this file in Step 1 (routing) and Step 2 (input collection). Output the tailored Intake Checklist to the teammate, then wait for inputs before drafting profile copy.

## Contents
1. Routing questions
2. Master intake matrix (NECESSARY / CONDITIONAL / NICE TO HAVE)
3. Apify configurations (copy-paste JSON) and Playwright probes
4. Turning crawl output into a Fact Sheet
5. When Apify is not available

## 1. Routing questions

Before asking, pre-fill what you can: the teammate's message, attachments, memory of earlier work for this client, existing agency deliverables (strategy deck, keyword or competitor research) and one fetch of the homepage (legal name, address, phone, services, platform, firewall hints in the footer and markup). In the pilot, this answered questions 1, 2, 5 and 6 before asking. Then ask the rest in ONE message (use a tappable-options tool if the interface has one, max 3 questions). Typically left: profile type, Persona / blue check, profile language. State your assumptions for the rest in one line so the teammate can correct them.

1. Business model and sub-type:
   - E-commerce: Shopify / WooCommerce / BigCommerce / Magento / custom
   - B2B: SaaS / consulting / agency / manufacturing / wholesale
   - Lead gen / local service: clinic / showroom / home or local service / hospitality / other
2. Where is the business legally based, and which countries does it sell to?
3. Profile type shown in Business Hub Overview: online business (website-led) or local location (address-led)? Is the blue check present?
4. What does Business Hub show for this profile right now: is there a Products section? Does Agent builder say "isn't available yet"?
5. Other brands or physical locations that need their own profile?
6. Profile language and document languages: decide with `language-and-markets.md` section 2 (customers' language first, then the website's main market, then GBP and reviews). Domestic one-language businesses: the local language. Export or international online businesses: English or the main market's language, with the other variant offered in the Pack.
7. Business variables still unknown after Step 0 (`business-matrix.md` section 1): physical presence, regulated or restricted category, who changes the website, price transparency.

Hybrid businesses: pick the model that drives revenue and add the other model's checks. Example: a showroom that also sells online is E-commerce primary with the Lead Gen / Local NAP checks added.

## 2. Master intake matrix

Legend: NECESSARY = do not draft Phase C copy without it (ask first). CONDITIONAL = necessary only for the stated model/feature. NICE TO HAVE = improves quality, never blocks.
Source column: ATTACH = teammate uploads a file. APIFY = pull with the config in section 3 (named by number). EITHER = whichever is faster.

| # | Input | Priority | Applies to | Source | Feeds phase |
|---|---|---|---|---|---|
| 1 | Business Hub Overview FULL-PAGE screenshot (name, address, profile type, blue check, Insights tiles with 7 and 28 days, Website access status + date and Discovery topics, which sit below the Mentions chart) | NECESSARY | ALL | ATTACH | A |
| 2 | Canonical website URL + sitemap URL (open /sitemap.xml or /sitemap_index.xml in a browser; attach the file or paste the list of page types) | NECESSARY | ALL | ATTACH | A, C |
| 3 | Core website copy: Home, About, Services/Products/Category hubs, Pricing, Contact, FAQ, footer | NECESSARY | ALL | APIFY 3.1 (core pages, footer kept) | B, C, D |
| 4 | Legal identity: registered name, address, OIB or registration number, as on the Persona submission | NECESSARY | ALL | ATTACH (client) | A, B |
| 5 | Google Business Profile data: name, address, phone, hours, primary/secondary categories, website URL. Check the GBP name for a slogan or keywords: the Hub inherits it and the name cannot be edited in the Hub | NECESSARY for Lead Gen / Local; CONDITIONAL for others (only if a GBP exists) | ALL | APIFY 3.3 or ATTACH screenshot | B |
| 6 | Shipping/delivery and returns/refund policy pages (full text) | NECESSARY for E-commerce; CONDITIONAL for B2B/Lead Gen (cancellation, SLA, service terms if public) | ALL | APIFY 3.2 | B, C |
| 7 | Brand assets: primary logo (as on site), cover photo candidate, 3+ authentic photos. Photos already on the client's website or GBP can be used as they are; originals are an optional upgrade | NECESSARY | ALL | ATTACH (Drive folder link). If the teammate asks you to collect them: Playwright 3.7 and 3.8 give verified URLs and a contact sheet, but originals still come from the client | C |
| 8 | robots.txt contents (open /robots.txt in a browser, paste the text) + CDN/WAF/security plugin in use (Cloudflare, Wordfence, Sucuri, hosting firewall) | NECESSARY | ALL | ATTACH | A |
| 9 | Product catalog source: Shopify connection status OR GMC/WooCommerce feed URL/file | CONDITIONAL (E-commerce) | E-com | ATTACH feed file/URL | D |
| 10 | Positioning / ICP / persona doc | CONDITIONAL (NECESSARY for B2B and Lead Gen; NICE for E-com) | ALL | ATTACH | C, D, E |
| 11 | Pricing / packages / starting ranges approved for public use | CONDITIONAL (B2B, Lead Gen) | B2B, Lead Gen | ATTACH or APIFY 3.1 pricing page | D |
| 12 | Client legal decisions: GPTBot training opt-out policy; AI phone call opt-out yes/no; feed terms acceptance | CONDITIONAL (GPTBot/feed only if feed planned; phone opt-out if a phone is listed) | ALL | ATTACH (email confirmation) | A |
| 13 | GA4 access or 28-day export of chatgpt.com sessions and key events | NICE TO HAVE (becomes NECESSARY for Phase E baseline numbers) | ALL | ATTACH | E |
| 14 | Top 3-5 competitors (names + domains) | NICE TO HAVE | ALL | ATTACH list, then APIFY 3.4 | E |
| 15 | FAQ, support tickets, sales objection log | NICE TO HAVE (NECESSARY if building a Business Agent) | ALL | ATTACH or APIFY 3.2 FAQ pages | D, E |
| 16 | GSC top 50 queries (last 3 months) + review themes | NICE TO HAVE | ALL | ATTACH GSC export; reviews via APIFY 3.3 | C, E |
| 17 | Schema/JSON-LD currently on site: run the homepage and one product/service/location page through validator.schema.org and attach screenshots or the extracted JSON | NICE TO HAVE (NECESSARY before writing schema tickets) | ALL | ATTACH or Playwright 3.7 | B, D |
| 19 | What happens after an enquiry: who contacts the lead and how fast (e.g. "within 24 h, usually a few hours") | NECESSARY for Lead Gen | LEAD | ATTACH (teammate answer) | D |
| 18 | Existing agency deliverables for this client: strategy or growth plan, keyword research, competitor analysis, GSC and GA4 exports, secret-shopper or sales-call findings | NICE TO HAVE (satisfies 10, 13, 14 and 16 when present) | ALL | ATTACH | C, D, E |

Output format for the teammate: three short lists (NECESSARY, CONDITIONAL - with the reason it applies to this client, NICE TO HAVE), each line ending with "Attach" or "Apify config 3.x". Mark anything already received as RECEIVED.

## 3. Apify configurations

Actor IDs verified 2026-11-24. Paste the JSON into the actor's Input (JSON view). Export results as JSON or Markdown and attach the dataset file to the chat.

When Claude runs the actors itself through an Apify connector:
- The account has a memory cap (16 GB on the free plan). website-content-crawler asks for 8 GB by default, so a second parallel run is refused. Pass `callOptions.memory` (4096 for playwright, 2048 for cheerio) and start runs with `waitSecs: 0`, then poll.
- Read datasets narrowly: `fields=url,crawl.httpStatusCode,metadata.title` first, then `fields=url,text` one page at a time with `limit=1` and `offset`. Never pull the `html` field into the conversation; use Playwright 3.7 for schema.
- Tool calls are a budget. A full run used about 45 calls; the crawl and probe phase should stay under 15.

### 3.1 Core website copy - apify/website-content-crawler

Important: the default `removeElementsCssSelector` strips `nav` and `footer`, which is exactly where address, phone, email and company ID live. This config keeps them.

```json
{
  "startUrls": [
    {"url": "https://CLIENTDOMAIN/"},
    {"url": "https://CLIENTDOMAIN/o-nama"},
    {"url": "https://CLIENTDOMAIN/kontakt"},
    {"url": "https://CLIENTDOMAIN/cijene"},
    {"url": "https://CLIENTDOMAIN/faq"}
  ],
  "useSitemaps": false,
  "crawlerType": "playwright:adaptive",
  "maxCrawlDepth": 1,
  "maxCrawlPages": 60,
  "maxResults": 60,
  "excludeUrlGlobs": [
    {"glob": "https://CLIENTDOMAIN/**/*\\?*"},
    {"glob": "https://CLIENTDOMAIN/blog/**"},
    {"glob": "https://CLIENTDOMAIN/**/tag/**"},
    {"glob": "https://CLIENTDOMAIN/**/page/**"},
    {"glob": "https://CLIENTDOMAIN/cart**"},
    {"glob": "https://CLIENTDOMAIN/checkout**"},
    {"glob": "https://CLIENTDOMAIN/my-account**"}
  ],
  "removeElementsCssSelector": "script, style, noscript, svg, [role=\"dialog\"], [aria-modal=\"true\"]",
  "htmlTransformer": "none",
  "removeCookieWarnings": true,
  "clickElementsCssSelector": "[aria-expanded=\"false\"]",
  "saveMarkdown": true,
  "respectRobotsTxtFile": false,
  "proxyConfiguration": {"useApifyProxy": true}
}
```

Firewall fallback: if a dataset returns a challenge page (Imunify360 "imunify-bot-check", Wordfence, Cloudflare) instead of content, rerun with `"proxyConfiguration": {"useApifyProxy": true, "apifyProxyGroups": ["RESIDENTIAL"]}` and keep both runs as evidence for the DEV-WAF ticket. A clean crawl does not prove OpenAI's IP ranges pass; only the Hub's Website access status does.

Adjust start URLs to the real paths (Croatian sites often use /o-nama, /kontakt, /usluge, /cjenik, /cesta-pitanja; English sites /about, /contact, /services, /pricing, /faq). For e-commerce, add 2-3 top category pages and 3 best-selling product pages instead of crawling the whole catalog. `htmlTransformer: none` is intentional: Readability drops footers and short pages. The output is noisier (menus repeat on every page) but complete. `useSitemaps` stays off so a large sitemap does not crowd the 60-page cap with product or blog URLs; depth 1 from the start URLs reaches the linked core pages. In the glob, `\\?` is an escaped literal question mark (an unescaped `?` matches any single character and would exclude every page). Schema is not captured here because scripts are stripped; use intake item 17.

Prioritize: Home, About, Contact, Services or top categories, Pricing, FAQ, Shipping, Returns, Terms, Privacy, Impressum-style company info page.

### 3.2 Policy and FAQ pages - same actor, exact URLs only

```json
{
  "startUrls": [
    {"url": "https://CLIENTDOMAIN/dostava"},
    {"url": "https://CLIENTDOMAIN/povrat-i-reklamacije"},
    {"url": "https://CLIENTDOMAIN/uvjeti-poslovanja"},
    {"url": "https://CLIENTDOMAIN/faq"}
  ],
  "maxCrawlDepth": 0,
  "crawlerType": "playwright:adaptive",
  "removeElementsCssSelector": "script, style, noscript, svg, [role=\"dialog\"], [aria-modal=\"true\"]",
  "htmlTransformer": "none",
  "clickElementsCssSelector": "[aria-expanded=\"false\"]",
  "removeCookieWarnings": true,
  "saveMarkdown": true,
  "saveContentTypes": "application/pdf",
  "proxyConfiguration": {"useApifyProxy": true}
}
```

`saveContentTypes` captures policies published only as PDFs (common for "Opći uvjeti poslovanja"). Flag PDF-only policies in Phase B: crawlers read HTML text far more reliably.

### 3.3 Google Business Profile - compass/crawler-google-places

Use the exact listing, not a keyword search, so you get the client's own record.

```json
{
  "startUrls": [{"url": "https://www.google.com/maps/place/...CLIENT_LISTING_URL..."}],
  "language": "hr",
  "maxCrawledPlacesPerSearch": 1,
  "scrapePlaceDetailPage": true,
  "maxReviews": 100,
  "reviewsSort": "newest",
  "scrapeReviewsPersonalData": false,
  "maxImages": 0
}
```

Finding the listing URL: the client's own site often links to its Google reviews; the `rldimm=` parameter in that link is the CID, so `https://www.google.com/maps?cid=<CID>` works as the start URL. Confirm the returned title and address are the client's before using any value.

If you only have a place ID, use `"placeIds": ["ChIJ..."]` instead of `startUrls`. Fields to pull into the Fact Sheet: title, categoryName, categories, address, phone, website, openingHours, permanentlyClosed/temporarilyClosed, plus review text themes. `scrapeReviewsPersonalData: false` keeps reviewer personal data out (GDPR).


GBP module additions (v1.3):
- Keep `maxReviews` at 100 with `reviewsSort: "newest"`: the owner reply rate and reply tone come from `responseFromOwnerText` / `responseFromOwnerDate` on each review.
- The public crawl does not show services descriptions, opening date, attributes set by the owner, special hours or pending Google updates. Ask the teammate for full-page screenshots of the GBP "Edit profile" panels and of Performance (6 months) - or read them in the dashboard through Claude in Chrome while the teammate is logged in.
- Ask in the intake: does the agency have Manager access to the GBP (NECESSARY for the GBP module); holiday hours for the next public holidays; does the client consult online or by phone across the whole country.

### 3.4 Competitor pages - apify/website-content-crawler

```json
{
  "startUrls": [
    {"url": "https://COMPETITOR1/"},
    {"url": "https://COMPETITOR1/pricing"},
    {"url": "https://COMPETITOR2/"},
    {"url": "https://COMPETITOR2/about"}
  ],
  "maxCrawlDepth": 0,
  "crawlerType": "playwright:adaptive",
  "htmlTransformer": "readableTextIfPossible",
  "saveMarkdown": true,
  "removeCookieWarnings": true,
  "proxyConfiguration": {"useApifyProxy": true}
}
```

Used only for Phase E prompt design and differentiation gaps. Never copy competitor claims into client copy.

### 3.5 Crawler-eye view (JS dependency test) - apify/website-content-crawler with raw HTTP

Run the same core URLs with a non-rendering client. Compare against 3.1: any fact present in 3.1 but missing here depends on JavaScript, and simple bots may not see it.

```json
{
  "startUrls": [
    {"url": "https://CLIENTDOMAIN/"},
    {"url": "https://CLIENTDOMAIN/kontakt"},
    {"url": "https://CLIENTDOMAIN/cijene"}
  ],
  "crawlerType": "cheerio",
  "maxCrawlDepth": 0,
  "removeElementsCssSelector": "script, style, noscript, svg",
  "htmlTransformer": "none",
  "saveMarkdown": true,
  "proxyConfiguration": {"useApifyProxy": true}
}
```

This is a proxy test only. It does not reproduce a firewall's treatment of OpenAI's own IP ranges; the Website access status in Business Hub is the authority on that.

### 3.6 Optional: GMC feed to OpenAI format

The community actor `data_daemon/chatgpt-product-feed-generator` converts Google Merchant / WooCommerce feeds. It is third-party; whatever produces the file, always run `scripts/validate_feed.py` on the output before upload. The bundled `scripts/convert_gmc_feed.py` does the same conversion locally without Apify.

### 3.7 Site probe with Playwright (schema, robots.txt, assets)

One navigation plus one evaluate returns what the crawl strips out. Navigate to the homepage first (fetch with a relative path fails on about:blank), then run:

```js
async () => {
  const ld = [...document.querySelectorAll('script[type="application/ld+json"]')].map(s => s.textContent);
  const r = await fetch(location.origin + '/robots.txt');
  const robots = r.status + '\n' + (await r.text());
  const imgs = [...document.querySelectorAll('img')]
    .map(i => ({src: i.currentSrc || i.src, alt: i.alt, w: i.naturalWidth, h: i.naturalHeight}))
    .filter(i => i.src && !i.src.startsWith('data:'));
  const links = [...new Set([...document.querySelectorAll('a[href]')].map(a => a.href)
    .filter(h => /facebook|instagram|linkedin|youtube|tiktok|mailto:|tel:|cjenik|pricing/.test(h)))];
  const h1 = [...document.querySelectorAll('h1')].map(h => h.textContent.trim());
  const icons = [...document.querySelectorAll('link[rel*="icon"]')].map(l => l.href);
  const firewall = /imunify-bot-check|wordfence|cf-chl|sucuri/i.test(document.documentElement.outerHTML);
  return JSON.stringify({ld, robots, imgs, links, h1, icons, firewall});
}
```

Read the result for: JSON-LD types, NAP, hours and sameAs (Phase B); robots groups for OAI-SearchBot, ChatGPT-User, GPTBot (Phase A); placeholder links such as `mailto:...@example.com` (Phase B); firewall markers (Phase A); logo and photo candidates (Phase C).

### 3.8 Photo contact sheet

To judge photos for the square crop without downloading them: in the same Playwright page, replace `document.body.innerHTML` with a grid of `<img>` tags (site images from 3.7 plus `imageUrls` from 3.3, Google URLs resized with `=w800-h450-k-no`), then take one full-page screenshot and look at it. Record each candidate's URL, subject and crop note.

Do not move binary files through the conversation (base64 in a tool call): it is slow and one wrong character corrupts the file. If Claude's sandbox cannot reach the client domain, deliver verified URLs and let the teammate download or request the originals.

## 4. Turning crawl output into a Fact Sheet

Before any drafting, build a Fact Sheet table from all inputs:

| Fact | Value | Source (URL or file + date) | Conflicts |
|---|---|---|---|

Rows to always include: legal name, public brand name, street address, postal code + city, country, phone (E.164 format, e.g. +385 1 234 5678), public email, website canonical URL, opening hours + time zone, primary category on GBP, what they sell (top 3-5 offerings in the client's own words), who it is for, where they serve/ship, proof points (years, certifications, numbers stated on site), shipping regions/times/costs, returns window/conditions/who pays, pricing visibility.

Rules:
- One fact, one row. If two sources disagree, keep both values in the row and mark the conflict. Phase B resolves conflicts; never pick silently.
- A fact with no source is not a fact. Use `[MISSING - VERIFY WITH CLIENT]`.
- Check the site against itself, not only against GBP and schema: the same figure (years in business, team size, clients served) often differs between Home and About. Record both values; neither goes into profile copy until the client confirms one.
- Note absolute or exclusive claims ("the only licensed...", "guaranteed in 90 days", "#1") as rows with source. They never go into profile copy, and in regulated categories they go to the client for legal review (Phase B).
- Price lists that the law requires to be public (for Croatia: Pravilnik o isticanju bazne cijene) are public facts. Whether the profile mentions them is still a client decision, but "keep prices private" is not an option for the website.
- EU consumer-law check for e-commerce: online consumer purchases carry a statutory 14-day withdrawal right in the EU. If the returns page states something shorter, flag it for the client's legal review; do not "correct" it in profile copy.

## 5. When Apify is not available

Ask the teammate to attach: a sitemap.xml or URL list, copy-pasted page text (or browser "Save as PDF") for each priority page including the footer, a GBP screenshot, and the robots.txt text. Mark crawl-dependent checks (JS dependency test) as "Not run - no crawl data".
