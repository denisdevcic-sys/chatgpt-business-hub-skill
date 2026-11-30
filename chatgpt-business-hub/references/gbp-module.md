# Google Business Profile (GBP) module

Last verified: 2026-11-29. Same confidence labels as `platform-facts.md` (OFFICIAL / HANDS-ON / UNVERIFIED). Re-check the VOLATILE rows if this date is more than 45 days old.

Why GBP sits in this skill: the ChatGPT Business Hub inherits the business name (and on local listings, often the address) from GBP, ChatGPT and Google's AI answers read GBP data and reviews, and both profiles must match the website. One Fact Sheet feeds both, and GBP is fixed first.

## 0. Routing

| Request | Run |
|---|---|
| Hub, client has a GBP (default) | Hub phases A-E + this module (audit, fixes, copy). One Pack covering both profiles. |
| GBP only ("optimiziraj Google profil", "GBP audit") | Steps 0-2, Phase B, this module. Pack titled for GBP; Hub sections left out. |
| Client has no GBP | Section 9 (creation track). |
| Several locations | One GBP per real, staffed location. Never create listings for virtual offices or for service areas. |

Language: one listing per real location, never one per language; description in the location's customer language; reply to reviews in the reviewer's language (`language-and-markets.md`). Business type rules (SABs, practitioners, chains, ineligible businesses) are in `business-matrix.md`.

Scope check: GBP work is often not in the agreed retainer. Compare with the client's scope (offer / activities sheet) and say in the run notes whether it fits an existing line (e.g. on-site SEO, ad-hoc hours) or needs a change request. Never put scope talk in the client Pack.

## 1. Access

- The client stays Primary owner. The agency asks for **Manager** access (Business Profile settings, "People and access"); Owner only if the client asks for it. Never ask for the client's Google password.
- Name, category and address edits can put the profile "under review" or trigger re-verification. Plan them as their own step, before the Hub session, and check the public profile 3-7 days later.
- Users can suggest edits ("Google updated your profile" notices). Check the dashboard for pending or applied Google updates at every audit.

## 2. Platform facts (VOLATILE)

| Fact | Confidence |
|---|---|
| The name must match the real-world name used on signage, website and documents. No taglines, slogans, keywords, service or location words added to it. Violations can lead to suspension. | OFFICIAL (GBP guidelines) |
| Description ("From the business"): up to 750 characters. No links, no promotional offers or prices, nothing misleading. | OFFICIAL |
| One primary category, up to 9 additional. The primary category carries the most weight; choose the closest real match, not the broadest. | OFFICIAL |
| Services: preset or custom services per category, each with an optional description (field counter shows 300). | HANDS-ON |
| Opening date and special hours (holidays) are separate fields. | OFFICIAL |
| Q&A: the My Business Q&A API was discontinued on 2025-11-03 and the public Q&A section has been phased out since December 2025. Google answers questions with Ask Maps (Gemini), built from the profile, reviews and website. | OFFICIAL (API) + third-party (public section) |
| Ask Maps availability: US and India, mobile, as of March 2026. Other countries: check on screen; do not promise it. | HANDS-ON / UNVERIFIED outside US+IN |
| Chat/messaging in GBP ended on 2024-07-31. WhatsApp chat buttons are reported in some markets. | OFFICIAL (end) / UNVERIFIED (WhatsApp) |
| Gemini app can connect to GBP (hours, updates, profile gaps); global rollout from June 2026. | OFFICIAL (Google blog) |
| "Collected info": details Google gathers from calls to businesses, reviewable in the dashboard (2026). | HANDS-ON - check on screen |
| Reviews: no incentives, no review gating (asking only happy customers), no reviews from staff or the owner, no review stations at the office. | OFFICIAL (prohibited and restricted content) |
| Not eligible for a GBP: online-only businesses without in-person contact, rental or for-sale properties, and listings for places the business does not operate. Service-area businesses hide the address. | OFFICIAL (GBP guidelines) |
| Photos: JPG or PNG, 10 KB-5 MB, recommended 720x720 px, minimum 250x250 px; no stock photos or heavy filters. | OFFICIAL |
| Updates (posts): up to 1,500 characters; optional, only if the client keeps them up. | OFFICIAL |

## 3. Audit (Phase B extension)

Inputs: Apify config 3.3 (public data, reviews with owner replies), a full-page screenshot of the GBP dashboard "Edit profile" panels (services, opening date, attributes are not all public), Performance screenshot (6 months).

Check and record in the Fact Sheet:
1. Name vs guidelines and vs website/legal name (slogan, keywords, spelling variants).
2. Primary and additional categories vs services on the website; flag categories that pull the anti-persona.
3. Description: present, accurate, within guidelines (run `check_description.py --gbp`).
4. Website and appointment links: final URL, no redirect chain; UTM decision consistent with earlier agency audits.
5. NAP: phone format, address string, map pin (on the entrance), unit/floor.
6. Hours, special hours for the next public holidays, opening date.
7. Services list and descriptions; attributes (online appointments, accessibility) only if verifiable.
8. Photos: logo, cover, exterior with street number, interior, team at work; dates of the newest photos; user photos that misrepresent the business.
9. Reviews: rating, count, newest 50-100, owner reply rate, reply tone, unanswered negatives, review link used on the website.
10. Duplicates and old listings: search Maps for name variants, old addresses, founders' names.
11. Pending Google updates and "Collected info", if shown.

Re-verify anything that becomes a client-facing finding on the live profile (Maps on desktop and mobile view) before it ships.

## 4. Copy and fields

Regulated categories (finance, legal, health): the rules of `profile-fields.md` section 1b apply to every GBP field and to review replies.

Description (750) formula, in the profile language: who and what (legal status exactly as the source states it) / for whom / main services / how the process works / where (office; nationwide or online only if confirmed) / fee basis only after the client decision / one verifiable proof point. No links, phone, email, prices, offers. Two variants when a client decision changes the copy. Run `python3 scripts/check_description.py --gbp --file gbp.txt --split`.

Services: one per entry door on the website, 1-2 plain sentences each, max 300 characters, same names as the website menu.

Categories: primary = closest match to what the client is paid for; additional = only real services. Give the English label and the expected local label, and say "confirm the exact label in the dropdown".

Links: website = canonical homepage (or the agreed UTM version); appointment link = contact page.

Photos brief: table Slot / Photo / Note. Prefer photos already on the website or GBP; add exterior with the street number and the entrance if missing. Do not name staff in the client document; describe roles.

## 5. Reviews

Reply rules (put the templates in the Pack appendix, in the client's language):
- Reply to every review within a few working days, signed as the team.
- Never add details the reviewer did not write: no amounts, debts, creditors, case status, or confirmation that the person is a client.
- No outcome or time promises. Thank, restate the service neutrally, invite negative reviewers to contact the office directly.
- Templates: positive, positive with a named advisor, neutral, negative, possible non-client or fake review.

Review requests: one standard message to every client after a completed process (SMS or email) with the profile's review short link. Never only to satisfied clients, never with incentives.

Website: if the site links to reviews with a name-based Google search URL, replace it with the stable place link (CID or review short link) when the name changes.

## 6. Updates (posts)

Optional and only if in scope. If used: one update per month at most, evergreen topics (process steps, documents needed, holiday hours), no offers in regulated categories, image from the website. A one-time setup does not include posts; the quarterly review can propose them.

## 7. Name change procedure

1. Client confirms the real-world name (website, signage, legal documents).
2. Edit the name in GBP alone, not together with category or address changes. Expect review; video re-verification is possible.
3. After the new name is live, update website links that depend on the old name.
4. Then ask OpenAI Support to align the Business Hub name (it cannot be edited in the Hub).
5. Log dates in the Entry Sheet change log. Expect slogan-keyword impressions to drop slightly; that is the guideline-compliant state.

## 8. Measurement

Baseline before the first edit, review in about 3 months together with the Hub: GBP Performance (profile interactions, calls, website clicks, directions, searches and top queries, 6-month view), rating and review count, owner reply rate, photo views if shown. No monthly reporting unless the scope says so.

## 9. Creating a new GBP

1. Search Maps for an existing or duplicate listing first; claim it instead of creating a new one.
2. Real staffed address, or service-area business with the address hidden. No virtual offices.
3. Name exactly as on the website and legal documents.
4. Primary category, description, hours, phone, website from the Fact Sheet.
5. Verification is done by the client (video or code); the agency never holds the client's Google login.
6. Add the agency as Manager after verification. Then run sections 3-8.

## 10. Where the output goes

- Pack: section "Google profil" (why it matters, what changes, field table, decisions such as name and review replies), review reply templates in the appendix.
- Developer Brief: website tickets the GBP audit produced (hours visible on site, schema `sameAs` with the GBP URL, stable review link in templates).
- Entry Sheet: `gbp_fields` in the JSON spec (sheet "GBP fields", description limit 750), GBP rows in `baseline`, GBP items in decisions and open items.
