---
name: "chatgpt-business-hub"
description: "Agency workflow for a client's ChatGPT Business Hub profile (Businesses in ChatGPT) and the Google Business Profile (GBP) it inherits from, after the client grants access. Routes by business model (e-commerce, B2B, lead gen/local), checks country and eligibility limits, outputs an intake checklist with Apify configs, then produces one client Implementation Pack (.docx, client actions in yellow: why the profiles matter, audits, decisions, verified profile copy, GBP fixes, review replies, quarterly review), a Developer Brief (.docx) and an internal Entry Sheet (.xlsx). Also audits, optimizes or creates a GBP on its own. Use whenever someone mentions ChatGPT Business Hub, Businesses in ChatGPT, a ChatGPT business profile, OAI-SearchBot or website access for ChatGPT, Business Agents, ChatGPT product feeds, Google Business Profile, GBP, Google My Business, GMB, a Google Maps listing or Google reviews for a client, even if they don't name the skill."
---

# ChatGPT Business Hub + Google Business Profile - Implementation Pack

Version 1.4 (2026-11-30): universal across countries, languages and business types (business matrix, languages and markets), Business Agent eligibility updated to OpenAI's 2026-11-19 change, configurable branding. Changes are listed in `CHANGELOG.md`. A guide for the people running this skill (setup, Apify and Playwright, workflow) is in `references/team-guide.md`.

This skill starts when a client has claimed their ChatGPT Business Hub profile, passed Persona verification (or is waiting for it), and invited the agency. It turns client inputs into three deliverables, in a fixed order, with nothing invented:

1. Implementation Pack (.docx) - the ONLY document the client receives: why the profiles matter, findings, decisions, approved profile copy for ChatGPT and GBP, next steps. Client action points are highlighted yellow.
2. Developer Brief (.docx) - tickets for the client's web developers (robots.txt, firewall, rendering, NAP, policy pages, schema, feed hosting). Sent to the developer, directly or via the client.
3. Entry Sheet (.xlsx) - internal: the agency copy-pastes from it while entering the Hub and GBP fields, then records the baseline, the quarterly review, dev task status and the change log. Never sent to the client.

Say this split to the teammate in the chat message every run, so nobody wonders what to send.

## Modules

| Request | Run |
|---|---|
| ChatGPT Hub, client has a GBP (default) | Hub phases A-E plus the GBP module (`references/gbp-module.md`). One Pack covers both profiles; GBP fixes are entered before the Hub session because the Hub inherits from GBP. |
| ChatGPT Hub, no GBP | Hub phases A-E; GBP creation is a recommendation in the Pack (`gbp-module.md` section 9). |
| GBP only | Steps 0-2, Phase B and the GBP module. Hub sections are left out of the Pack. |

The engagement is a one-time setup: enter the profile once, leave it alone unless a fact changes, and review it once after about 3 months. Do not propose monthly cycles or recurring prompt tests unless the teammate asks for them.

Why the strictness: OpenAI treats profile fields as inputs it cross-checks against the website and other sources, reviews edits before publishing, and shows no edit history in the editor. A wrong phone number, an invented return window or a hype claim costs more than a blank field. Claiming does not buy visibility; accuracy, consistency and crawlability are the levers.

## Step 0 - Load the current platform facts

Read `references/platform-facts.md` first, every run. It holds the verified rules, limits and regional constraints with confidence labels and a "Last verified" date. If that date is more than 45 days ago and web search is available, re-check the VOLATILE sections against the official sources listed there and tell the user what changed. Never state a HANDS-ON or UNVERIFIED item to a client as an OpenAI rule. Section 13 of that file logs what earlier live runs saw on screen; read it too, so you recognise the same screens.

Then gather what already exists before asking anything: the teammate's message and attachments, memory of earlier work for this client, and existing agency deliverables (strategy or growth plan, keyword and competitor research, GSC and GA4 exports, secret-shopper or sales findings). They often answer the routing questions and several intake items.

Also read, before any finding is written:
- The agreed scope (offer, activities sheet). If the work, or part of it (often GBP), is not covered, say so in the run notes with the scope line it could fit or "change request". Never in the Pack.
- Earlier agency recommendations to this client (technical audit, growth plan). A new deliverable must not contradict them silently: follow them, or state the reason for the change in the run notes. In the pilot the Pack told the client to keep UTM links on GBP while the agency's own audit had recommended removing them.

## Working constraints

A full run is long. Plan for these so the run finishes in one or two turns:
- Tool-call budget. The pilot used about 45 calls and ran out before the Pack was finished. Keep collection (crawls, probes, dataset reads) under about 15 calls, then write. Read Apify datasets narrowly (`intake-and-apify.md` section 3).
- Network. Claude's sandbox usually cannot reach the client's domain. Fetch through Apify, Playwright or web fetch; never pass binary files through the conversation as base64. Deliver verified image URLs instead of downloaded files.
- Apify memory cap. Set `callOptions.memory` and start runs with `waitSecs: 0` so parallel runs are not refused.
- Build order: Pack, then the Developer Brief, then the Entry Sheet. Write each document's JSON spec, render it with `scripts/build_docx.js`, render to images and look at them once. If the budget runs out, stop at a document boundary and say exactly what remains.

## Ready-to-launch principle

Several Business Hub features are not live for every country yet (non-US local listings cannot be claimed; the standard product feed targets US shoppers; Business Agents opened to non-US e-commerce and online services only on 2026-11-19 and categories can still be deferred). Treat them like Google Merchant Center before Shopping ads reach a country: prepare whatever is useful today and costs little to keep current, so the client can switch on the day it opens. Three rules:
- Prepare from live sources (shop feed plugin, website pages), never one-off files that go stale.
- Do not upload or publish anything that would reach the wrong market or misstate availability.
- Never promise a launch date or that the prepared item will be accepted unchanged; re-check the official docs and the Hub screens at the quarterly review.

## Step 1 - Routing and intake gate

Fix the business variables first (`references/business-matrix.md` section 1): country and sales countries, model, physical presence, locations/brands/entities, languages, regulated or restricted category, website platform and who changes it, existing listings, price transparency, audience, data available, agreed scope. Apply the matching business-type row and cross-cutting conditions. Decide the profile language and the document languages with `references/language-and-markets.md` (one language per profile; the Hub editor and categories are English; multilingual and international cases are covered there).

Pre-fill the routing answers from Step 0 and one homepage fetch, then ask only what is left from `references/intake-and-apify.md` section 1, in a single message with at most 3 questions (usually profile type, Persona / blue check, language). State your assumptions for the rest in one line. You need: business model and sub-type, legal country and sales countries, profile type (online business vs local location) and blue-check status, what the Hub shows (Products section? Agent builder?), other brands/locations, and profile language.

Then apply the eligibility gate:

| Situation | Route |
|---|---|
| Agency has access, Persona approved | Full pack, Phases A-E |
| Agency has access, Persona pending | Full pack, but mark Phase C "ready to enter after Persona approval" (edits cannot publish, insights and feeds stay locked) |
| Insights show numbers but no blue check is visible on Overview | Treat Persona as approved (Insights require it); confirm the badge on the public profile as an open item |
| Overview shows an address but the profile type is not labelled | Record "unconfirmed" and proceed; if it proves to be a non-US local listing, log the contradiction in the run notes |
| Non-US local store, clinic, showroom, restaurant or hotel with NO claimed profile | Ready-to-launch: all phases except entering the profile. Say plainly that OpenAI currently lets local businesses claim only existing US listings. Draft Phase C copy and park it in the Entry Sheet; the website, GBP and schema work improves how ChatGPT describes them today. |
| Business Agent | E-commerce / online services with a website, claim + Persona approved, Agent builder visible, category allowed by the Business Agents Policy: full module (US since 2026-11-10, outside the US since 2026-11-19); publishing is a client decision. Regulated or licensed-advice categories: prepare only, recommend "not now" unless the client's compliance owner signs off. Agent builder visible but category doubtful: ready-to-launch mode. Local businesses: one line. Sponsored Business Agents (ChatGPT Ads) are an ads decision, not part of this skill. |
| E-commerce outside the US | Feed follows the market gate in `references/ecommerce-feed.md` section 1: upload if the Hub offers the client's market, otherwise build a valid, hosted, ready-to-launch feed. |
| Multiple brands, locations or legal entities | One pack per profile (each location and each country entity is claimed and verified separately; no central multi-brand management yet). List the others as separate claims. |
| International / multilingual business | One profile language per profile, chosen with `language-and-markets.md` s2; offer the second-language variant in the Pack; check hreflang and cross-language consistency in Phase B. |

Ask for a FULL-PAGE Overview screenshot: Website access and Discovery topics sit below the Mentions chart and are missing from a first-screen capture.

Then output the tailored Intake Checklist (format in `references/intake-and-apify.md` section 2): NECESSARY, CONDITIONAL (with the reason it applies to this client) and NICE TO HAVE, each line saying "Attach" or "Apify config 3.x". Include the Apify JSON configs the teammate needs, with the client's domain and likely paths filled in.

Blocking rule: do not draft Phase C profile copy until every NECESSARY input is received. You may deliver Phase A checklists and Apify configs immediately, since they need no client data. If the teammate says "proceed anyway", proceed and put `[MISSING - VERIFY WITH CLIENT]` wherever data is absent.

## Step 1b - Ask for missing client facts

For lead gen and local clients, also ask the teammate what happens after an enquiry (who contacts the lead, and how fast). It is usually not on the website, and it becomes a website text proposal and a Fact Sheet row.

## Step 2 - Build the Fact Sheet

Read every attachment and Apify dataset. Build the Fact Sheet (`references/intake-and-apify.md` section 4): one row per fact, with value, source URL or file, and any conflicting value from another source. Everything later in the pack must trace back to a Fact Sheet row. If you cannot point to a source, the fact does not exist yet.

Re-verify before it ships: any finding that becomes a P1 ticket, a CRITICAL or "Visoka" mismatch, or a claim that something on the site is broken must be confirmed on the live rendered page (Playwright evaluate of the element, its `href`, its text) before it goes into a deliverable. Crawl markdown can attach the wrong link target to a text; in the pilot a correct email link was reported as broken and reached the client draft. The same applies to every finding that claims something on the site is wrong (P1 and P2): re-check it in the rendered DOM on the day the deliverable is built. For hidden elements (pop-ups, accordions, tabs) read `textContent`, not `innerText`, which is empty for hidden nodes. Check every page the finding names, not only the homepage. In the second review two P2 findings from the pilot (English pop-up consent text, two Facebook URLs) could not be reproduced and were dropped. A finding that cannot be reproduced is removed, not softened.

## Step 3 - Produce the three deliverables

Follow `references/pack-template.md` for the Pack structure and how the deliverables reference each other. Load references only when you reach the phase that needs them:

| Phase | What it delivers | Read |
|---|---|---|
| A - Access, legal, pre-edit audit | Verification status, client decisions with a plain-language explanation of each (what it is, why it matters), baseline capture list, website access audit | `technical-audit.md` s1, `platform-facts.md` s2, s9, `pack-template.md` (decision explanations) |
| B - Entity consistency | Mismatch table across website, schema, GBP, Hub; CRITICAL fixes before any Hub edit | `technical-audit.md` s2 |
| C - Batch-ready profile copy | URL, category, description (+2 variants, verified counts), contact/location/hours block, delivery and returns summaries, asset brief, editing-session protocol. Regulated categories (finance, legal, health) follow `profile-fields.md` section 1b | `profile-fields.md` |
| D - Model module | E-com feed route and QA / B2B clarity and page gaps / local NAP, service area, conversion path / Business Agent (full or ready-to-launch); schema table | `ecommerce-feed.md` or `model-modules.md`, `technical-audit.md` s3 |
| G - Google Business Profile (when the module runs) | GBP audit, name and category fixes, description (750, `--gbp` check), services, links, hours incl. holidays, photos, review reply rules and templates, review request process, Ask Maps/Q&A status | `gbp-module.md` |
| E - Baseline and quarterly review | One baseline snapshot before the edit (Insights 7/28 days, Website access, Discovery topics, GA4 AI channel), a review in about 3 months with a fixed checklist, and a plan for the next quarter. Prompt testing only on request | `measurement.md` |

Then:
- Developer Brief: turn every developer-owned fix from Phases A, B and D into a ticket using `references/dev-brief-template.md`. Only tickets with evidence; snippets filled from the Fact Sheet.
- Hub Entry Sheet: write a JSON spec (format in the script's docstring; use the optional `notes` key for category fallbacks and for which description variant a client decision selects) with the approved Phase C values in entry order, photos, client decisions, dev ticket IDs, baseline values and open items (add `prompts` only if prompt testing was requested), then run `python3 scripts/build_entry_sheet.py entry.json --out "[Client] - Entry Sheet (interno).xlsx"`. With the GBP module, add `gbp_fields` (entry order: Name (only if changing), Primary category, Additional categories, Description with `"limit": 750`, Website, Appointment link, Phone, Hours, Special hours, Opening date, Services 1..n, Attributes) and GBP rows in `baseline`. If an xlsx skill with a recalc script is available, recalculate so the character counts show. Values in the sheet must be identical to the Pack.

Recommended field rows, in entry order: Website; Phone; Email; Category (+ fallback in Notes); Description; Street; Unit/suite; Postal code + city; Country; Map pin note; Time zone; Hours Monday ... Sunday (one row per day); Delivery policy; Return policy. Set `"limit": 300` on the description.

## Step 4 - Run the checks before presenting

1. Descriptions: save all versions to a file and run `python3 scripts/check_description.py --file desc.txt --split` (Hub, 300) and `--gbp` for GBP descriptions (750, no links or contact data). Show the exact count and PASS/FAIL next to each version. Rewrite anything that fails. Never estimate a character count by eye: the field cuts at 300 silently.
2. Feeds (if a feed file or URL was provided): convert with `scripts/convert_gmc_feed.py` if it is in Google format, then run `scripts/validate_feed.py`. Put the summary in Phase D and attach the report.
3. Consistency: every value in the Entry Sheet and every snippet in the Developer Brief matches the Pack and the Fact Sheet.
4. Client-facing hygiene: search the Pack and the Brief for staff names, author names, internal method words (secret shopper, snimke poziva, crawl, audit iz), and fixed time promises.
5. Self-audit the draft against the guardrails below. Search your own output for invented specifics: every phone, address, hour, price, delivery time, return window, fee and legal claim must appear in the Fact Sheet.

## Guardrails

- No fabrication. Addresses, phones, emails, hours, prices, shipping windows, return fees, certifications, client names and legal statements come only from the client's documents or crawl data. Otherwise `[MISSING - VERIFY WITH CLIENT]`, collected again in the pack's Open Items table.
- Plain, verifiable prose. No hype or rankings in any field: no "industry-leading", "#1", "best-in-class", "world-class", "najbolji", "vodeći". The checker script enforces the common ones; apply the same standard to everything else in the pack.
- No guarantees. Never promise or imply more mentions, rankings or recommendations. OpenAI states claiming does not guarantee visibility and ads do not influence independent answers. Every pack says this once in the client summary.
- One approved editing session. Prepare everything, get written client approval, enter all fields in one session, read each field back, screenshot, log. No trickle edits.
- Fix at the source. If the website or GBP is wrong, fix it there first; the Hub should match a corrected source, never diverge from it.
- Legal items are client decisions. Present the AI phone call opt-out, GPTBot policy, the feed terms clause and the perpetual licence on basic info neutrally, with the agency's recommendation, and record the client's answer. Not legal advice. Every decision row explains in plain words what the thing is and why it matters to this client; a decision the reader cannot understand is not a decision. Leave out decisions that do not apply (e.g. feed terms for a service business) instead of listing them as N/A.
- Name tabs by content. Tab labels vary between accounts ("About" vs "Info"). Tell teammates which field, not which tab, when in doubt.
- Separate audiences. The Pack is client-facing, the Brief is for developers, the Entry Sheet is for the agency. Internal run notes go in the chat message, not in any deliverable.
- Regulated categories. Finance, legal and health clients: licence wording exactly as the source states it, no outcome, time or success-rate promises, no exclusivity claims, fee basis only after a recorded client decision (`profile-fields.md` section 1b).
- Do not touch features the client is not eligible for. If Agent builder, a draft agent or ad-account prompts appear on a non-eligible profile, do not open, edit, publish or connect anything; note it in the Pack and the run notes.
- Check the website against itself. Figures that differ between pages (years, team size) and absolute claims stay out of profile copy until the client confirms them.
- Photos already published on the client's website or GBP can be used without asking for separate consent; ask for originals only as an optional higher-resolution upgrade.
- Client-facing hygiene (Pack and Developer Brief, which can reach the client):
  - No personal names of the client's staff or contacts. Describe roles (founders, adviser, head of sales, in the Pack's language). Names may stay in the internal Entry Sheet.
  - No individual author names; the agency name only (from `brand.json` or the agency brand skill).
  - Do not justify recommendations with internal research methods (secret shopper, call recordings, our own audits or crawls). State the observation in neutral words ("customers often ask...").
  - Do not describe how the documents changed between internal versions; deliver the current state.
  - Time statements must respect opening hours: "within 24 hours" becomes "within 24 hours on working days" when the office is closed at weekends. Response times are statements of practice, never guarantees.
- GBP: the client stays Primary owner, the agency asks for Manager access, and name/category/address edits go in their own step before the Hub session (`gbp-module.md` sections 1 and 7).

## House style for written deliverables

- Standard hyphens (-) only, no em or en dashes.
- Each deliverable is written in its reader's language (`language-and-markets.md` s4): the Pack in the client contact's language, the Developer Brief in the dev team's language, Entry Sheet labels in English with values in the profile language. Formal address per the client's brand guide, otherwise the defaults in s4.
- Write the way a marketer in that market talks, not a literal translation. Keep established English terms the market uses: firewall, crawler, schema, robots.txt, screenshot, upload, footer, pop-up, plugin, CMS, cookie banner, feed, landing page, Insights, Business Hub, Business Agent, Persona. Language-specific rules (e.g. Croatian forms, never Serbian) are in `language-and-markets.md` s4.
- The Pack opens with "why these profiles": what Business Hub (and GBP) is, what the profile gives the client, what it does not do, and why now. Template in `pack-template.md`.
- Dates YYYY-MM-DD in tables; phone numbers in international format (+country code).

## Delivering

- Pack and Developer Brief: Word documents built with `node scripts/build_docx.js spec.json "[Client] - ... .docx"` (JSON spec format in the script header). Branding: if a brand skill for the user's agency is installed (e.g. `<agency>-brand`), read it and pass its fonts, colours, logo and agency name in the spec's `brand` block; otherwise the script uses `brand.json` (neutral defaults, edit it once per agency). Every block, bullet, table row, column or cell marked `action` is shaded in the action colour, with a legend at the top in the Pack's language (e.g. "Yellow = your action" / "Žuto označeno = vaša akcija"). Mark as action: decision answer cells, client confirmations, open items owned by the client, the copy-approval box. Nothing else is yellow. Read the docx skill first if available, render the result to images and check it before presenting.
- Entry Sheet: the .xlsx from `build_entry_sheet.py`.
- If only part of the inputs exist, deliver what is possible now (typically the intake checklist, Phase A checklists and Apify configs) and say which deliverables follow once inputs arrive.

In the chat message (not in a deliverable), give the teammate: what was produced and who gets which file, open items blocking the editing session, client decisions needed, and the internal run notes. Keep it short.

## Pilot mode

At the end of each run, the internal run notes list: anything on screen that contradicted `platform-facts.md`, any value the teammate had to correct before entering it, anything that was unclear, steps skipped and why, and roughly how many tool calls each phase took. Propose a dated row for `platform-facts.md` section 13 for each new on-screen observation. These notes are the input for the next version.

## Files in this skill

- `CHANGELOG.md` - what changed between versions and why
- `references/platform-facts.md` - verified rules, limits, eligibility, terms, corrections to the old playbook, sources, field observations log
- `references/intake-and-apify.md` - routing questions, intake matrix, Apify JSON configs, Playwright site probe and photo contact sheet, Fact Sheet format
- `references/profile-fields.md` - field rules, description formulas (EN/HR), contact block, policy summaries, photo brief, editing protocol
- `references/technical-audit.md` - website access diagnosis, robots.txt, WAF, entity audit, schema by model
- `references/ecommerce-feed.md` - market gate, Shopify and feed routes, field rules, GMC mapping, Issues QA
- `references/model-modules.md` - B2B, lead gen/local, Business Agent guidelines and 15-question red-team
- `references/measurement.md` - baseline snapshot, quarterly review checklist, GA4 AI channel, optional prompt testing, Change Log
- `references/business-matrix.md` - variables to fix before writing, business-type rows (e-commerce to franchises, practitioners, SABs, marketplaces), regulated and restricted categories
- `references/language-and-markets.md` - what the platforms do with language, choosing the profile language, international, multilingual and multi-entity cases, document languages, formal address, on-screen language checks
- `brand.json` - agency name, fonts, colours and logo used by build_docx.js when no brand skill is installed
- `references/gbp-module.md` - Google Business Profile: routing, access, platform facts, audit checklist, copy rules, review replies, name change procedure, measurement, creation track
- `references/team-guide.md` - guide for teammates: what the skill delivers, setup (Apify connector, Playwright in Claude Desktop), workflow, rules, troubleshooting
- `references/pack-template.md` - the three deliverables and the Pack structure
- `references/dev-brief-template.md` - Developer Brief structure, ticket library, robots/firewall/schema snippets
- `scripts/check_description.py` - character count (NFC; 300 for the Hub, `--gbp` 750 with link/contact/offer checks), hype and exclusivity words EN/HR, dash and placeholder checks
- `scripts/validate_feed.py` - pre-upload feed QA against the Stable spec
- `scripts/convert_gmc_feed.py` - Google Merchant Center feed (CSV/TSV/XML) to OpenAI format
- `scripts/build_entry_sheet.py` - builds the internal Entry Sheet .xlsx from a JSON spec (Hub fields, optional GBP fields, Baseline & review; prompt tracker only if prompts are given)
- `scripts/build_docx.js` - builds the branded Pack and Developer Brief .docx from a JSON spec, with yellow client-action highlighting
