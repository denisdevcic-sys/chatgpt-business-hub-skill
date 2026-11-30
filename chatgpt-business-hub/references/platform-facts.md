# Platform facts: Businesses in ChatGPT / Business Hub

Last verified: 2026-11-30 (beta launched 2026-11-10; Terms revised 2026-11-18; non-US e-commerce and online services opened to claims and Business Agents 2026-11-19). Field observations added 2026-11-24 from the first live pilot (section 13).

Read this file at the start of every run. Business Hub is in beta and changes weekly. If today is more than 45 days after the date above and web search is available, re-check the facts marked VOLATILE against the official sources at the bottom before relying on them, and tell the user which facts changed.

Confidence labels:
- OFFICIAL: stated in OpenAI Help Center, developer docs, policies or terms.
- HANDS-ON: observed and reported by practitioners in the live editor (not documented by OpenAI). Treat as likely, and confirm on screen.
- UNVERIFIED: circulating claims we could not confirm. Never present these as fact to clients.

## Contents
1. Eligibility and regional limits
2. Access, verification and agency roles
3. Editable fields and editor behavior
4. Review, publishing and permanence
5. Insights
6. Product feeds
7. Business Agents
8. Crawlers and website access
9. Terms and legal flags
10. Analytics attribution
11. Corrections to the original agency playbook
12. Sources
13. Field observations from live runs

## 1. Eligibility and regional limits (VOLATILE)

| Fact | Confidence |
|---|---|
| A business can be claimed where ChatGPT is available and the required verification is supported. Availability depends on location and business type. | OFFICIAL |
| Eligible online businesses without a listing may see an option to add one. | OFFICIAL |
| Local stores and restaurants can currently claim only an existing U.S. listing. A non-US clinic, showroom, restaurant, hotel or shop location cannot be claimed or added as a local listing yet. Multi-location businesses claim each location separately; no central management across brands yet (third-party reports). | OFFICIAL |
| Online businesses with a website (e-commerce, SaaS, consultancies, agencies) can claim outside the US, including the EU. | OFFICIAL (via "where ChatGPT is available") + HANDS-ON reports from NL, DE, IT, ES, IN |
| Whether a non-US service business with a physical office is treated as an "online business" is not documented. Some practitioners report service businesses going through the website path; others were told to wait. | UNVERIFIED |
| OpenAI may decline a business or defer whole categories until safeguards exist. Eligibility requirements may change. | OFFICIAL |

Practical routing for the agency (non-US portfolio): if agency access was granted, the claim already succeeded, so record which profile type it is (online business vs local location) from the Overview page and proceed. The Overview does not label the type explicitly: an address under the name does not prove a local listing (a Croatian service business with an office showed its address there). Record what the screen shows and mark the type "unconfirmed" rather than guessing; if it turns out to be a non-US local listing, log it as a contradiction of the row above. If a teammate triggers this skill for a non-US local business that has NOT been claimed, deliver the ready-to-launch track described in SKILL.md (everything except entering the profile).

## 2. Access, verification and agency roles

| Fact | Confidence |
|---|---|
| Claim verification methods: business phone (SMS or automated call), business email code, website domain (DNS TXT record), Shopify store connection. Only the methods offered for that listing appear. | OFFICIAL |
| Persona identity verification is required before you can publish changes, connect a product feed, view insights, or create an agent. Claim approval alone is not enough. | OFFICIAL |
| The blue check (verified badge) appears only after Persona approval. | OFFICIAL |
| The blue check may not be visible on the Overview page itself. If Insights tiles show numbers, Persona is approved (Insights require it); confirm the badge on the public profile. | HANDS-ON (pilot 2026-11-24) |
| Persona may ask for government ID, business registration information and proof of authority. Name, address and registration/tax number must match official records (for Croatia: sudski registar / obrtni registar, OIB). | OFFICIAL (Croatian specifics are agency guidance) |
| The admin who claimed the business can add teammates and grant an agency access to manage the business or its agent. Each person uses their own ChatGPT account. | OFFICIAL |
| If the business was claimed inside a ChatGPT workspace, invitees may need to be workspace members. If an agency invite is blocked, contact OpenAI Support. Do not forward a personal claim invitation. | OFFICIAL |
| Overview page shows an Invite button; the Business list (breadcrumb) shows all profiles on the account, unverified ones as Pending. | HANDS-ON |
| Each distinct brand is managed separately; no central parent-company management. Claiming the main brand does not claim its locations. Brands on a "managed claim process" have location profiles locked by default. | OFFICIAL |
| A locked listing shows "Contact support". An already-claimed listing can be disputed via the ••• menu > Dispute ownership (requires Persona). | OFFICIAL |

## 3. Editable fields and editor behavior

OFFICIAL field list after claim + Persona: website, business description, product or service category, logo, delivery policy, return policy, plus cover photo and other optional details.

Editor tabs: practitioners report five tabs. Names differ between accounts and over time ("About" vs "Info", "Hours" vs "Opening hours"). Always refer to fields by what they contain, not by tab name. (HANDS-ON)

| Field / behavior | Detail | Confidence |
|---|---|---|
| Business name | Not editable in any tab after verification. | HANDS-ON (consistent across reports) |
| Business name source | For a business with a Google Business Profile, the Hub name matched the GBP name exactly, including a slogan ("Brand \| tagline"). Check the GBP name BEFORE the client claims; afterwards the fix is: rename GBP, then ask OpenAI Support. | HANDS-ON (pilot 2026-11-24) |
| Category | ONE category from a searchable dropdown. Suggestion chips under the dropdown REPLACE the category, they do not add a second one. Auto-suggestions are often wrong (reported: "Electronics store" for a marketing service, "Home goods store" for a real estate agency). | HANDS-ON |
| Description language | One description field; OpenAI does not document multiple languages per profile. Editor and categories are English. See `language-and-markets.md`. | UNVERIFIED / HANDS-ON |
| Description | Field labelled "More about your business (optional)". Hard stop at 300 characters, spaces included. Longer text is cut off without warning, sometimes mid-word. | HANDS-ON (multiple independent tests) |
| Contact | One phone number (with country code picker), one business email, one website. Website must be a full https:// address. | HANDS-ON |
| Photos | Multi-file upload. First photo is the cover. Displayed as squares cropped from the centre. This tab uses a Submit button; other tabs use Save. Easy to reorder and leave without submitting. | HANDS-ON |
| Location | Street address chosen from a search box; "Unit, suite, etc." is a separate optional field. Saving opens "Confirm your business location" with a map pin. No option observed to hide the address or set a service area. | HANDS-ON |
| Hours | Per-day open/close times, "Closed" per day. Business time zone set separately; all hours display in that zone. Set the time zone first (e.g. Europe/Zagreb). | HANDS-ON |
| Saves | A save can fail on first attempt ("Couldn't confirm your save. Try again to check"). Always read the field back after saving. | HANDS-ON |
| Delivery and return policy fields | Exist per Help Center; practitioners also report delivery/returns questions during new-profile creation. Exact UI not well documented. | OFFICIAL (existence) |

## 4. Review, publishing and permanence

| Fact | Confidence |
|---|---|
| OpenAI reviews and publishes changes; updates take time to appear in a listing or answer. A saved change does not mean every answer reflects it. ChatGPT also uses other sources. | OFFICIAL |
| There is no single "submit all" button. "Batch" in this skill means: prepare and approve everything first, then enter all fields in one editing session, read back every field, and log the date. | Agency method based on HANDS-ON editor behavior |
| No documented approval email for profile edits. Verify by checking the live profile/preview, not by waiting for an email. | OFFICIAL (absence) |
| Only unpublished draft profiles can be deleted. OpenAI Support cannot delete, unpublish or hide a published profile. | OFFICIAL |
| If Persona is used to create a NEW profile, approval publishes it automatically. | OFFICIAL |
| No edit history or version view has been reported in the editor (claim originated in the old playbook, not confirmed by OpenAI). Screenshot before editing regardless. | UNVERIFIED (safe practice) |

## 5. Insights

| Fact | Confidence |
|---|---|
| Insights: Mentions, Website clicks, Discovery topics. Aggregated, past 28 days. | OFFICIAL |
| Overview also shows Profile views, a 7 or 28 day toggle, and Brand insights / Agent insights tabs. Top five discovery topics on Overview. | HANDS-ON |
| Overview also shows a "Get started" carousel (e.g. "Connect an ad account", "Reach more people") and an "Invite" and "Manage ad accounts" control in the header. Website access and Discovery topics sit below the Mentions chart, so a screenshot of the first screen misses them: ask for a full-page screenshot. | HANDS-ON (pilot 2026-11-24) |
| Online business mention = ChatGPT references the business's website. Brand name alone does NOT count. | OFFICIAL |
| Local business mention = ChatGPT shows a result for that location, even if nobody opens it. | OFFICIAL |
| Discovery topics are aggregate themes, not prompts and not a measure of intent. | OFFICIAL |
| A blank metric can mean below threshold, still collecting, or unavailable. It is not zero. Record as "Below threshold / unknown". | OFFICIAL |
| Businesses never receive individual prompts or conversations, including Business Agent chats. | OFFICIAL |
| Website clicks count clicks on links in ChatGPT; they do not confirm visits or conversions. | HANDS-ON (tooltip text reported) |

## 6. Product feeds (VOLATILE)

| Fact | Confidence |
|---|---|
| Shopify: connect the store from Business Hub or the ChatGPT app in Shopify admin; the Shopify catalog supplies product details, prices and availability. | OFFICIAL |
| Others: Persona first, then Business Hub > Products > choose the countries and currencies where you sell > deliver the feed by manual upload (CSV), hosted HTTPS URL, or SFTP. | OFFICIAL |
| Products page tabs: Feeds, Upload history, Issues (rejected rows). A preview checks sample rows before you confirm. | HANDS-ON |
| Stable schema: 9 required fields (item_id, title, description, url, brand, seller_name, image_url, availability, price) PLUS required geo fields target_countries and store_country. | OFFICIAL |
| The standard OpenAI-format upload currently targets the US. Standard uploads use US regardless of the geo columns. The shared format represents US, CA, MX. Other markets only after OpenAI confirms the integration and its countries/currencies. A EUR price or .hr URL does not select a market. | OFFICIAL |
| Google-compatible feeds (id, link, image_link...) are processed as Google format ONLY if OpenAI confirms that format for your registered feed; otherwise use OpenAI field names. | OFFICIAL |
| Accepted legacy aliases: id/sku -> item_id, item_group_id -> group_id, enable_search -> is_eligible_search, etc. | OFFICIAL |
| is_eligible_search=false makes an item ineligible at the next processed snapshot. Items omitted from full snapshots are retained up to 14 days. | OFFICIAL |
| Connecting a feed does not publish an agent or guarantee recommendations. | OFFICIAL |
| Products must follow OpenAI Commerce policies (prohibited products and merchant practices). | OFFICIAL |

Full field rules: references/ecommerce-feed.md.

## 7. Business Agents (VOLATILE)

| Fact | Confidence |
|---|---|
| Available to eligible e-commerce and online service businesses with a website that meet the Business Agents Policy: in the US since launch (2026-11-10) and outside the US since OpenAI's update note of 2026-11-19. Being verified does not make a business eligible; OpenAI considers category and intended use and may defer a category. | OFFICIAL (announcement update note) + multiple third-party confirmations |
| Agents must not give advice that legally requires a professional licence and must not ask for health details, government IDs, or financial or login credentials. They must not invent offerings, prices, credentials, reviews, guarantees or results, or hide material fees or conditions. | OFFICIAL (Business Agents Policy, as reported) |
| Sponsored Business Agents: an ad format in ChatGPT Ads Manager that opens a chat with the advertiser's agent, rolling out to eligible advertisers from late November 2026. Separate from organic agents and from this skill. | OFFICIAL (advertiser update, reported 2026-11-25) |
| Requires approved claim + approved Persona. Cannot be created while verification is pending or failed. | OFFICIAL |
| Shopify setup may auto-create a draft agent. Shopify is not required. | OFFICIAL |
| The agent explains products and policies and links to the website. It cannot complete purchases, make bookings, or check a customer's order. It does not use data from a ChatGPT plugin the business may have. | OFFICIAL |
| The agent must be clear it is AI representing the business, not a human, independent adviser or OpenAI-endorsed. | OFFICIAL (policy) |
| Preview with real customer questions before publishing; publishing is a separate, optional step. | OFFICIAL |
| Non-eligible profiles may show "Agent builder isn't available yet". | HANDS-ON |
| A non-US profile (before the 2026-11-19 change was known to the skill) showed "Agent builder" and "Products" in the left menu and a "Get ready to chat with customers - review your business agent's guidelines... before publishing it" card, i.e. a draft agent may exist (consistent with Terms 5.1). Explained by the 2026-11-19 change. Do not open, edit or publish it without a client decision; log it in the run notes. | HANDS-ON (pilot 2026-11-24) |
| OpenAI may create and configure an agent for a business before it elects to use it (Terms 5.1). | OFFICIAL |

OpenAI has said it plans to expand agents to more markets and categories, with no dates (reported by third parties, not in the Help Center).

Non-US clients from 2026-11-19: e-commerce and online services may be eligible; check Agent builder on screen and the category against the policy. Regulated or licensed-advice categories (finance, credit, insurance, legal, health): prepare the knowledge inputs only (FAQ answers, policy clarity, escalation contacts, useful on the website anyway) and recommend "not now" unless the client's compliance owner signs off. Never publish without a written client decision.

## 8. Crawlers and website access

| Fact | Confidence |
|---|---|
| OAI-SearchBot surfaces sites in ChatGPT search. Sites opted out are not shown in search answers (may still appear as navigational links). IP ranges: https://openai.com/searchbot.json | OFFICIAL |
| GPTBot crawls for model training. Independent of search. IP ranges: https://openai.com/gptbot.json | OFFICIAL |
| ChatGPT-User fetches pages for user-initiated actions; robots.txt rules may not apply; not used to decide search inclusion. IP ranges: https://openai.com/chatgpt-user.json | OFFICIAL |
| OAI-AdsBot visits only pages submitted as ads. | OFFICIAL |
| robots.txt changes take about 24 hours to affect search. | OFFICIAL |
| Business Hub Overview shows "Website access" (e.g. "Access confirmed" with a date). Page code names further statuses: Couldn't read website, Access blocked, Not read yet, No website, Check requested, Checking; failure reasons robots_blocked, robots_unreachable, fetch_failed; a re-check request with cooldown. OpenAI has not documented what the check covers or which crawler runs it, so a GPTBot-only block could in theory affect it. | HANDS-ON (from page code) |

## 9. Terms and legal flags (Businesses in ChatGPT Terms, last updated 2026-11-18)

Not legal advice. Surface these to the client and let them decide.
- 4.1: OpenAI may create and display a listing whether or not you claim it. Claiming does not give exclusive control.
- 4.1: By using Business Hub, the business agrees OpenAI's AI assistant may call it on behalf of users (e.g. asking about hours or making a reservation). Opt-out is a separate "Stop AI phone calls" page linked from the Terms, where the business number is entered. It is NOT a toggle inside the editor.
- 4.2: Licence to display basic business information (name, address, contact details, category, hours, website) is perpetual and irrevocable.
- 3 (Product Feed): a business that provides a feed must let OpenAI's crawlers and agents access its websites, and text-and-data-mining opt-outs have no effect against OpenAI. This conflicts with blocking GPTBot for a client that connects a feed. Get client sign-off before connecting a feed.
- 5.2: release of claims now limited to claims arising from the Business Agent (narrowed on 2026-11-18).
- 10: termination does not oblige OpenAI to delete products that used the data.

## 10. Analytics attribution

| Fact | Confidence |
|---|---|
| ChatGPT appends utm_source=chatgpt.com to most outbound links (citations, "More" sources) but no utm_medium. In GA4 default channel grouping such sessions can land as chatgpt.com / (not set) and "Unassigned"; untagged clicks with referrer land as chatgpt.com / referral. Shopping links have been seen with utm_medium=feed. | HANDS-ON (widely reported) |
| 2026-10-08 to 2026-10-15: OpenAI bug dropped UTM and referrer; ChatGPT clicks showed as Direct. Annotate this window in GA4. | HANDS-ON (reported, acknowledged as bug) |
| Hub "Website clicks" will not equal GA4 sessions (no-JS loads, consent banners, blocked analytics, clicks without page load). Compare trends, not absolutes. | Agency guidance |

## 11. Corrections to the original agency playbook (v1.0)

| Playbook said | Verified reality |
|---|---|
| Business Agent "US Beta / Expanding" with eligibility check | US at launch; since 2026-11-19 also e-commerce and online services outside the US, subject to the Business Agents Policy category check. Local businesses not covered. |
| "Get Quote" readiness for Lead Gen / Local | "Get Quote" is an Apps/plugin conversion spec on developers.openai.com, not a Business Hub feature. Removed from the Hub checklist. |
| Local businesses claim per location | Outside the US, local stores and restaurants cannot claim at all yet. |
| AI voice call opt-out toggle in Hub | Separate "Stop AI phone calls" page linked from the Terms. |
| Feed: 9 required fields, CSV/JSONL/TSV | 9 required + target_countries + store_country in Stable spec. Delivery: manual CSV, hosted URL or SFTP. Standard upload targets the US, so non-US stores prepare a ready-to-launch feed and upload when their market is offered. |
| "48 total attributes" | Not stated in current docs. Removed. |
| Legacy Google Merchant Center column mapping works | Only id/sku and item_group_id are general aliases. Full Google format needs OpenAI confirmation for your feed. Use convert_gmc_feed.py. |
| `is_eligible_search=false` hides "immediately" | Ineligible from the next processed snapshot. |
| Submit all edits in "one single batch" | No batch button. Per-tab Save; Photos uses Submit. One approved editing session instead. |
| Wait for OpenAI's approval email | Not documented for edits. Check the live profile. |
| "Safely Disallow GPTBot" | Still valid for profile-only clients. If a product feed is connected, the Terms require crawler access and void TDM opt-outs. Flag for client legal decision. |
| Define exact service area in Location | No service-area option observed in the editor. State service area in the description and on the website instead. |
| GA4 segment on utm_source=chatgpt.com | Needed, but build a custom channel group above Referral; default grouping drops tagged visits into Unassigned. |
| Insights 28-day only | 7 or 28 days; Profile views and Agent insights tab also reported. |

## 12. Sources

Official:
- Help Center, Setting up your business on ChatGPT: https://help.openai.com/en/articles/20001635-setting-up-your-business-on-chatgpt
- Product feed schema (Stable): https://developers.openai.com/commerce/specs/file-upload/products
- Submit product feeds: https://developers.openai.com/commerce/guides/submit-product-feeds
- File upload overview (SFTP, retention): https://developers.openai.com/commerce/specs/file-upload/overview
- OpenAI crawlers: https://developers.openai.com/api/docs/bots
- Businesses in ChatGPT policy: https://openai.com/policies/businesses-in-chatgpt/
- Business Agents Policy: https://openai.com/policies/business-agents-policy/
- Businesses in ChatGPT Terms: https://openai.com/policies/businesses-in-chatgpt-terms/
- Commerce policies: https://openai.com/policies/commerce-policies/

Hands-on practitioner reports used above (beta UI, may change):
- Rankability editor tour (2026-11-11): https://www.rankability.com/blog/chatgpt-business-hub/
- Rankability website access statuses: https://www.rankability.com/blog/chatgpt-website-access-status/
- Mission OM tab names: https://mission-om.de/en/blog/chatgpt-business-hub
- That Marketing Buddy category/description test: https://thatmarketingbuddy.com/blog/chatgpt-business-hub
- Search Engine Roundtable on UTM bug (2026-10-14): https://www.seroundtable.com/utm-parameters-missing-chatgpt-42299.html

## 13. Field observations from live runs

Append one dated line per observation that differs from, or is missing in, the sections above. Promote to the main table once seen twice or confirmed by OpenAI.

| Date | Client type / country | Observation | Section affected |
|---|---|---|---|
| 2026-11-24 | Lead gen, financial services, HR | Hub name inherited from GBP including a slogan; not editable | 3 |
| 2026-11-24 | Lead gen, financial services, HR | Overview showed the office address under the name; profile type not labelled | 1 |
| 2026-11-24 | Lead gen, financial services, HR | Insights visible, no blue check on Overview | 2 |
| 2026-11-24 | Lead gen, financial services, HR | Agent builder + Products menu + "Get ready to chat with customers" card on a non-US profile | 7 |
| 2026-11-24 | Lead gen, financial services, HR | Ads entry points ("Connect an ad account", "Manage ad accounts") on Overview; not covered by this skill | 5 |
| 2026-11-24 | Lead gen, HR | Client GA4 property already had a channel named "AI Assistant" | 10 |
| 2026-11-29 | Lead gen, financial services, HR | Second review: two pilot P2 website findings (English pop-up consent text, two Facebook URLs) not reproducible on the live site; dropped. Not a platform fact - logged as a run-quality lesson (SKILL.md re-verification rule) | - |
| 2026-11-29 | Lead gen, financial services, HR | GBP name carries a slogan ("Brand | tagline"), against Google's name guidelines; the Hub inherited it. Fix order: GBP rename, then OpenAI Support | 3 |
| 2026-11-30 | All | platform-facts.md had Business Agents as US-only on 2026-11-24, five days after OpenAI's 2026-11-19 update note. Lesson: search for announcement update notes, not only the Help Center | 7 |
