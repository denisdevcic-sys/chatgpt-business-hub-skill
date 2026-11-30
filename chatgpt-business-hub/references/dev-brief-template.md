# Developer Brief - template and ticket library

A separate document for the client's developers (in-house, agency like an external dev studio, or hosting provider). It contains only website and infrastructure work, written as tickets a developer can pick up without reading the rest of the pack. Deliver it as .docx built with scripts/build_docx.js (Ahelon brand). Write it in the language the dev team works in (ask; default Croatian for Croatian clients), keep code, field names and URLs in English, and keep the terms developers use (firewall, whitelist, footer, pop-up, plugin, template, schema). Every ticket's "Found" line describes something re-verified on the live rendered page. Tickets blocked by a client decision say so in the ticket header ("Blokirano odlukom klijenta"). Where the agency writes page text through the CMS, the ticket names both owners.

Include only tickets that the audit actually found a problem for. A short brief with five real tickets beats a long checklist.

## Contents
1. Document structure
2. Ticket format
3. Ticket library (pick what applies)
4. Snippets

## 1. Document structure

```
# [Client] - Website changes for ChatGPT visibility
Date | Prepared by [agency contact] | Questions to: [email]

Why this matters (3 sentences max): ChatGPT reads the website to describe and cite the business.
Its business profile is cross-checked against the site, so the site must be reachable by OpenAI's
crawlers and must state the same facts as the profile. Nothing here changes how Google ranks the site
negatively; most items also help classic SEO.

Summary table: ID | Priority | Title | Effort (S/M/L) | Owner
P1 = blocks ChatGPT from reading the site or shows wrong facts. Do first.
P2 = structured data and policy clarity. Within 2-4 weeks.
P3 = content and nice-to-have. Plan with the agency.

[Tickets]

How we verify: the agency re-checks each ticket and marks it Verified in the shared Entry Sheet (Dev tasks tab).
```

## 2. Ticket format

```
### DEV-0X [Title]
Priority: P1/P2/P3 | Effort: S/M/L | Area: robots / firewall / rendering / NAP / policy / schema / feed / redirects
Why: one or two sentences, non-technical.
Found: the exact evidence (URL, current robots.txt lines, screenshot reference, crawl comparison).
Change: precise instruction, with the snippet or exact text.
Done when: testable acceptance criteria.
Do not: anything that would cause harm if over-applied (e.g. do not allow all bots globally).
```

Every value in a snippet (address, phone, hours, prices, policy terms) must come from the Fact Sheet after Phase B conflicts are resolved. Unresolved values stay `[MISSING - VERIFY WITH CLIENT]` and the ticket is marked "Blocked by client decision".

## 3. Ticket library

| ID | When to include | Priority |
|---|---|---|
| DEV-ROBOTS | robots.txt blocks OAI-SearchBot or ChatGPT-User, or a `User-agent: *` Disallow covers commercial pages | P1 |
| DEV-WAF | Website access shows blocked/couldn't read while robots.txt is clean; Cloudflare "Block AI bots" / Bot Fight Mode, Wordfence, Sucuri or hosting bot protection active | P1 |
| DEV-ROBOTS-UNREACHABLE | /robots.txt errors, times out, redirects in a loop or is challenged | P1 |
| DEV-REDIRECTS | Profile URL needs more than one redirect; mixed http/https or www/non-www | P1 |
| DEV-CONSENT | Content is withheld until cookie consent (content wall rather than an overlay) | P1 |
| DEV-RENDER | Prices, address, hours or policies only appear after JavaScript runs (crawl comparison 3.1 vs 3.5) or only inside click-to-load tabs | P1 for NAP/prices, P2 otherwise |
| DEV-NAP | Footer, Contact page and schema disagree on name, address, phone, email or hours | P1 |
| DEV-POLICY-HTML | Shipping, returns or terms exist only as PDF, image or popup | P2 |
| DEV-SCHEMA-ORG | No or wrong `Organization` JSON-LD | P2 |
| DEV-SCHEMA-LOCAL | Local business without correct `LocalBusiness` subtype, hours, geo | P2 |
| DEV-SCHEMA-PRODUCT | Store without `Product`/`Offer`, or prices/availability in schema differ from the page | P2 |
| DEV-SCHEMA-RETURNS | Store without `MerchantReturnPolicy` / `OfferShippingDetails`, or values differ from policy pages | P2 |
| DEV-SCHEMA-SERVICE | B2B/local without `Service` or `SoftwareApplication` on core pages | P2 |
| DEV-FEED | E-commerce: configure the feed plugin to output the OpenAI-format feed at a stable HTTPS URL, refreshed at least daily (see ecommerce-feed.md) | P2 (P1 once the market is open) |
| DEV-SITEMAP | No XML sitemap, or sitemap lists redirected/404/noindex URLs | P3 |
| DEV-PLACEHOLDER | Theme placeholder links in live markup (`mailto:...@example.com`, demo phone numbers) | P1 |
| DEV-HOURS | Opening hours in schema/GBP but not in visible text (footer + contact page) | P1 for local/lead gen, P2 otherwise |
| DEV-FORM-CONSENT | Form consent text in the wrong language or linking to the wrong page | P2 |
| DEV-SOCIAL | Two URLs for the same social network across header, contact block and schema sameAs; GBP missing from sameAs | P2 |
| DEV-CONTENT-PAGES | B2B page gaps or local service-area page (content team builds, dev provides templates) | P3 |

GA4 channel setup and Business Hub entry are agency tasks, not developer tickets. Do not put them in the brief.

GBP module tickets (v1.3), only with evidence:
- Opening hours visible as text on the site (footer or contact page), same values as schema and GBP.
- `sameAs` in Organization / LocalBusiness schema includes the GBP place URL (`https://www.google.com/maps?cid=...`) and only social profiles the site actually links to.
- Review widgets or "see all reviews" buttons that use a name-based Google search URL: switch to the stable place or review link, especially before a GBP name change.

Client-facing hygiene: the Brief can be forwarded to the client. No staff names, no individual author names (agency name only), no references to internal research methods; state evidence as what the page shows today.

## 4. Snippets

Replace every [bracketed] placeholder from the Fact Sheet before handing the brief over; until then the JSON snippets are intentionally not valid JSON, so nobody can deploy them half-filled.

### robots.txt (training opt-out chosen by client)

```
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: GPTBot
Disallow: /
```
Done when: https://DOMAIN/robots.txt returns 200 with these groups; no other group above blocks them; existing rules for other bots unchanged. If the client allows training or connects a product feed, replace the GPTBot group with `Allow: /` (client decision in the pack).

Note for the developer: it is not documented which OpenAI crawler Business Hub uses for its "Website access" check. If the status stays blocked after this change with only GPTBot disallowed, tell the agency: that is useful evidence, not a reason to change the client's training decision on your own.

### Firewall (generic, adapt to the platform)

- Cloudflare: check the AI-bot blocking setting and Bot Fight Mode in the security/bots settings, and any WAF custom rules matching "bot" or user agents. Allow OAI-SearchBot and ChatGPT-User by user agent AND verify by IP, using the ranges published at https://openai.com/searchbot.json and https://openai.com/chatgpt-user.json (plus https://openai.com/gptbot.json only if training is allowed). Menu names change; search the dashboard for "AI" and "bots".
- Wordfence / Sucuri / hosting firewalls: whitelist the same IP ranges; relax rate limiting for them.
- Imunify360 (Plesk/cPanel): add the same ranges to the Imunify360 whitelist and exclude them from the bot challenge (JS/CAPTCHA). It runs at server level, so a WordPress-only whitelist is not enough.
- Include gptbot.json only after the client's GPTBot decision; say so in the ticket.
Done when: Business Hub Overview shows "Access confirmed" with a date after the change, or the agency confirms server logs show 200 responses to OAI-SearchBot.
Do not: disable bot protection globally.

### Organization (homepage)

```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "[Brand name]",
  "legalName": "[Registered name, e.g. Primjer d.o.o.]",
  "url": "https://[domain]/",
  "logo": "https://[domain]/[logo].png",
  "email": "[public email]",
  "telephone": "+385 [number]",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "[street and number]",
    "postalCode": "[postal code]",
    "addressLocality": "[city]",
    "addressCountry": "HR"
  },
  "vatID": "[HR + OIB, only if shown on the site]",
  "sameAs": ["[GBP URL]", "[LinkedIn URL]", "[Facebook URL]", "[Instagram URL]"]
}
```

### LocalBusiness (location page; replace the type with the most specific subtype)

```json
{
  "@context": "https://schema.org",
  "@type": "Dentist",
  "name": "[Name]",
  "url": "https://[domain]/[location-page]",
  "telephone": "+385 [number]",
  "address": {"@type": "PostalAddress", "streetAddress": "[street]", "postalCode": "[code]", "addressLocality": "[city]", "addressCountry": "HR"},
  "geo": {"@type": "GeoCoordinates", "latitude": [lat], "longitude": [lng]},
  "openingHoursSpecification": [
    {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "08:00", "closes": "20:00"}
  ],
  "areaServed": ["[City]", "[Region]"]
}
```

### Product with offer, shipping and returns (product template)

```json
{
  "@context": "https://schema.org",
  "@type": "Product",
  "name": "[Product name incl. variant]",
  "image": ["https://[domain]/[image].jpg"],
  "description": "[Plain-text description]",
  "sku": "[SKU = feed item_id]",
  "gtin13": "[only if real]",
  "brand": {"@type": "Brand", "name": "[Brand]"},
  "offers": {
    "@type": "Offer",
    "url": "https://[domain]/[product-url]",
    "price": "24.90",
    "priceCurrency": "EUR",
    "availability": "https://schema.org/InStock",
    "shippingDetails": {
      "@type": "OfferShippingDetails",
      "shippingRate": {"@type": "MonetaryAmount", "value": "[rate]", "currency": "EUR"},
      "shippingDestination": {"@type": "DefinedRegion", "addressCountry": "HR"},
      "deliveryTime": {
        "@type": "ShippingDeliveryTime",
        "handlingTime": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 2, "unitCode": "DAY"},
        "transitTime": {"@type": "QuantitativeValue", "minValue": 1, "maxValue": 3, "unitCode": "DAY"}
      }
    },
    "hasMerchantReturnPolicy": {
      "@type": "MerchantReturnPolicy",
      "applicableCountry": "HR",
      "returnPolicyCategory": "https://schema.org/MerchantReturnFiniteReturnWindow",
      "merchantReturnDays": 14,
      "returnMethod": "https://schema.org/ReturnByMail",
      "returnFees": "https://schema.org/ReturnShippingFees"
    }
  }
}
```
The numbers above are placeholders showing the format, not defaults. Done when: the Rich Results Test or validator.schema.org parses the page without errors and every value equals the visible page and the product feed.

### Policy pages as HTML

Done when: /[shipping-page] and /[returns-page] are normal HTML pages linked from the footer, stating regions, dispatch time, delivery windows, costs and free-shipping threshold; return window, conditions, exclusions, refund method and timing, who pays return shipping. A PDF may stay as a download link, but the text must be on the page.
