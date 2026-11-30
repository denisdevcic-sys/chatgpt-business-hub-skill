# Phase C: Profile fields, copy formulas and asset brief

Every field must be traceable to the Fact Sheet. If the Fact Sheet lacks a value, write `[MISSING - VERIFY WITH CLIENT]` and keep going. Never fill a gap with a plausible guess: OpenAI cross-checks profile fields against the website and other sources, and a confident wrong fact (a phone number, a return window) does more damage than a blank.

## Contents
1. Writing rules for every field
1b. Regulated categories (finance, legal, health)
2. Website URL
3. Category
4. Business description (formulas, examples, verification)
5. Contact, location and hours block
6. Delivery and returns policy summaries
7. Logo, cover and gallery brief
8. Editing session protocol ("batch")

## 1. Writing rules for every field

- Plain declarative sentences a model can verify against the website. Each sentence should be checkable on a live page.
- No superlatives or rankings: best, leading, #1, world-class, industry-leading, revolutionary, najbolji, vodeći, br. 1, nenadmašan. `scripts/check_description.py` blocks these.
- Claims like "certified", "award-winning", "since 1998", "500+ clients" are allowed only if the exact claim appears on the client's site or a cited third party. Otherwise drop it.
- Use the words customers use (from GSC queries, GBP categories, reviews) rather than internal product names.
- Agency house style: standard hyphen (-), never em or en dashes. Croatian copy uses standard Croatian forms, not Serbian (postotak not procenat, tjedan not nedelja, tisuća not hiljada, uvjeti not uslovi, sigurnost not bezbednost).
- No URLs, emails or phone numbers inside the description: they have their own fields.

## 1b. Regulated categories (finance, legal, health)

Financial intermediaries, debt advisers, lenders, insurers, law firms, clinics and pharmacies get stricter copy, because a model may repeat the profile as advice:
- State the licence or registration exactly as the website or the regulator's decision words it ("kreditni posrednik s odobrenjem Ministarstva financija"), never a paraphrase that widens it.
- No outcome, approval, time or success-rate promises: not "we will unblock you in 90 days", not "high success rate", not "guaranteed loan".
- No exclusivity claims ("the only licensed...") even if the site makes them; flag them in Phase B for the client's legal review.
- Fees: the fee basis (how it is calculated, when it is paid) may go into the description only after a recorded client decision; amounts stay on the website's price page.
- Write two description variants when a client decision changes the copy (e.g. with and without the fee basis). Both go into the Entry Sheet with a note saying which decision selects which.

## 2. Website URL

Enter the canonical root the client wants cited, full https, e.g. `https://example.hr`. Check against the crawl:
- Final URL after redirects (http -> https, non-www -> www or reverse). Enter the final one so there is no redirect chain.
- No UTM or tracking parameters, no campaign landing pages, no shortened links.
- Regional subdomain or language folder: only if that is where the core content lives. For a Croatian business with /en/, use the root unless the English site is the commercial site.
- Must load without a login or a content-blocking consent wall (see technical-audit.md).

Mentions for an online business count only when ChatGPT cites this website, so this is the highest-stakes field.

## 3. Category

Business Hub allows ONE category. Suggestion chips replace the current category instead of adding one. Process:
1. List 3 candidate categories in plain customer language, drawn from GBP primary category, the H1 of the homepage, and top GSC queries.
2. Pick the one that describes what the business sells or does for the customer, not the method ("Online tea shop" beats "Online media company" for a store with a blog).
3. Record the exact category name as it appears in the dropdown (teammate confirms on screen; categories are predefined). Give the label in English and in the profile language, because the dropdown may follow the account's interface language (e.g. "Financial consultant" / "Financijski savjetnik"). Prefer the label that matches the GBP primary category unless it misdescribes the business.
4. Warn: do not click suggestion chips after selecting.

In the pack, output: recommended category, two fallbacks if the exact label does not exist, and one line on why.

## 4. Business description

Limit: 300 characters including spaces. Target 230-290: room for a fact, no risk of a silent cut. Content order: (a) what you sell or do, (b) who it is for, (c) where you operate or ship, (d) one verifiable differentiator or proof point.

### Formulas

E-commerce (EN): `[Brand] is an online store selling [2-3 core product categories] for [customer]. It ships from [city/country] to [regions] with [fact: dispatch time / warranty / return window].`
E-commerce (HR): `[Brand] je online trgovina koja prodaje [2-3 kategorije proizvoda] za [kupce]. Narudžbe šalje iz [grad] u [regije] uz [činjenica: rok otpreme / jamstvo / rok povrata].`

B2B (EN): `[Brand] provides [service/software] for [ICP: company type, size, industry] that need [concrete job]. It works with clients in [regions/languages] through [engagement model] and [verifiable proof].`
B2B (HR): `[Brand] pruža [uslugu/softver] za [ICP] kojima treba [konkretan posao]. Radi s klijentima u [regije] kroz [model suradnje], uz [provjerljiv dokaz].`

Lead gen / local (EN): `[Brand] is a [service category] in [city/region] offering [3-4 concrete services] for [residential/commercial clients]. [Booking or consultation process, or a verifiable credential].`
Lead gen / local (HR): `[Brand] je [kategorija usluge] u [grad/regija] koja nudi [3-4 konkretne usluge] za [privatne/poslovne klijente]. [Način rezervacije ili provjerljiva kvalifikacija].`

### Worked example (fictional business "Čajnica Primjer"; never reuse its facts for a real client)

Inputs from Fact Sheet: online tea shop, Zagreb, sells loose-leaf teas + accessories, ships HR and EU, dispatch 1-2 working days (shipping page), 14-day returns (returns page).

Bad (FAIL): "Vodeći hrvatski brend - najbolja matcha u regiji! Premium kvaliteta za vaš wellness ritual."
Good (PASS): "Čajnica Primjer je hrvatska online trgovina koja prodaje rinfuzne čajeve, pribor za pripremu čaja i biljne dodatke prehrani za kupce u Hrvatskoj i EU. Narudžbe se šalju iz Zagreba unutar 1-2 radna dana, a povrat je moguć u roku od 14 dana."

### Verification step (mandatory)

1. Save the primary description and 2 variants to a text file, one per blank-line block.
2. Run `python3 scripts/check_description.py --file desc.txt --split`.
3. Paste the exact reported count next to each version in the pack ("231 / 300, checker PASS"). Never estimate the count by eye.
4. If any version FAILS, rewrite and re-run before presenting it.
5. For each sentence, list the source URL in a small "Claim -> Source" table under the description. Any claim without a source gets removed or flagged.

Variants: offer variant B with a different emphasis (e.g. audience-first) and variant C in the second language if the client serves both Croatian and international buyers. Recommend one.

## 5. Contact, location and hours block

Output as a block the teammate types in exactly:

```
Phone: +385 1 234 5678            (E.164 with spaces; one number only)
Email: info@example.hr            (public inbox that is monitored)
Website: https://example.hr       (same as section 2)
Street (choose from search): Ilica 1
Unit/suite field: 2. kat           (only if the site shows it)
Postal code / City: 10000 Zagreb
Country: Croatia
Time zone: Europe/Zagreb          (set BEFORE hours)
Hours: Mon-Fri 09:00-17:00, Sat 09:00-13:00, Sun Closed
Map pin: on the customer entrance, not the building centroid
```

Business name: there is no name field to fill. The Hub shows the name it inherited (for GBP businesses, the GBP name, slogan included). If it is wrong, the fix is on GBP first, then an OpenAI Support request; record it as a client decision, not a field.

Rules: match GBP and the website footer exactly; no P.O. boxes; if the business has no customer-facing address (online-only), say so and ask whether to show the registered office at all. The editor offers no service-area setting: put the served region in the description and on the website instead. Phone listed here is the number OpenAI's AI assistant may call (see Phase A opt-out decision).

## 6. Delivery and returns policy summaries

Summaries must match the live pages in substance. Write them as short factual sentences, each with its source URL.

Delivery (e-commerce, required): regions/countries served; dispatch time; delivery windows per method; costs and free-shipping threshold; carriers if stated.
Returns (e-commerce, required): return window and from when it counts; condition requirements; excluded items (hygiene, custom, sale items if stated); refund method and timing; who pays return shipping; how to start a return.

B2B: usually "Not applicable - services delivered under individual contracts" unless public terms exist (cancellation, onboarding SLA, trial terms). Lead gen / local: cancellation or rescheduling policy for appointments if public; otherwise N/A with a one-line reason.

For N/A, the instruction in the Entry Sheet is "leave the field empty", not the N/A sentence: the sentence explains the choice in the Pack, it is not profile copy. Do not put a complaints policy into the return field.

If the website has no policy page, do not write one: output `[MISSING - client must publish a policy page first]` and add it to Phase B fixes.

## 7. Logo, cover and gallery brief

Display reality: photos show as centre-cropped squares; the first photo in the Photos tab is the cover. Brief every image for a square crop.

| Slot | Requirement | E-commerce | B2B | Lead gen / local |
|---|---|---|---|---|
| Logo | Exactly the logo in the site header; legible at small square/round size; solid or transparent background. OpenAI publishes no size spec; agency default is a square PNG of at least 512 px | Same | Same | Same |
| Cover (photo 1) | Subject centred, no text overlays, no promo badges, no stock imagery | Hero product lineup or product in use | Real team, office, or a clean product UI screen | Storefront with signage, showroom/clinic interior |
| Photo 2 | Authentic, current | Best-seller close-up | Product UI or service deliverable (anonymised) | Staff at work (consent needed only for new, unpublished photos) |
| Photo 3 | Authentic, current | Packaging / unboxing | Workshop or client session (consent needed only for new, unpublished photos) | Completed project / treatment room |
| Photos 4+ (optional) | Fill gaps | Category variety | Team / certifications on wall | Exterior for wayfinding, parking |

For each slot, output: filename or Drive link (from the client folder) or `[MISSING - request from client]`, one-line description, and crop note. Remind the teammate the Photos tab needs Submit.

## 8. Editing session protocol ("batch")

There is no single submit button. The Hub Entry Sheet (scripts/build_entry_sheet.py) holds every value in entry order with live character counts; enter from it. Do this:
1. Client approves the full Phase C sheet in writing.
2. Baseline screenshots exist (Phase A).
3. One person enters every field in one session, in this order: Contact (website first) > About/Info (category, then description) > Location > Hours (time zone first) > Photos (then Submit).
4. After each Save, reload and read the field back. Retry if "Couldn't confirm your save" appears.
5. Screenshot the editor and the profile preview after the session. Log date, person, fields changed in the Change Log (measurement.md).
6. Do not edit again for at least 14 days unless a fact was wrong. Repeated micro-edits make it impossible to attribute changes.
7. Check the live profile after a few days; compare with the approved sheet to catch trimmed or altered fields.
