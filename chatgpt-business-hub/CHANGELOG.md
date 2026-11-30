# Changelog

## 1.4 - 2026-11-30

Universal release: prepared for use across agencies, countries, languages and business types.

- New `references/language-and-markets.md`: what the Hub and GBP do with language (English editor and categories, one description, multiple languages undocumented), choosing one profile language, international, multilingual-country and multi-entity cases, hreflang and cross-language consistency, document languages, formal address defaults, on-screen language checks.
- New `references/business-matrix.md`: 13 variables fixed before writing, 17 business-type rows (pure e-commerce to franchises, practitioners, service-area businesses, marketplaces, nonprofits), regulated, restricted and sensitive-audience conditions.
- Business Agents: OpenAI opened them to e-commerce and online service businesses outside the US on 2026-11-19. platform-facts.md section 7, the SKILL.md gate and model-modules.md section 3 updated; regulated categories prepare only and need a compliance sign-off; Sponsored Business Agents noted as a separate ads product.
- Branding is configurable: `brand.json` plus an optional `brand` block in the docx spec; an installed `<agency>-brand` skill is used when present. No agency defaults are hard-coded.
- House style and hygiene rules are language-neutral; language-specific rules moved to `language-and-markets.md`.
- Client-identifying details removed from references and the changelog; team guide rewritten in English for any agency.

## 1.3 - 2026-11-29

Changes after the second review of the first pilot (lead gen, regulated financial services, non-US), re-run with all agency files for that client.

New: Google Business Profile module
- `references/gbp-module.md`: routing (Hub + GBP, GBP only, no GBP), Manager access, dated platform facts (name rules, 750-character description, Q&A shut down and replaced by Ask Maps, chat ended, review policy, photo specs), audit checklist, copy rules, review reply rules and templates, review request process, name change procedure, measurement, creation track.
- SKILL.md: frontmatter covers GBP triggers; new Modules table; Phase G in the phase table; one Pack covers both profiles; GBP edits go before the Hub session because the Hub inherits the name.
- `check_description.py --gbp`: 750 limit, blocks links/email/phone, warns on offer and price words. New warnings for exclusivity and time promises ("jedini", "u roku od", "N dana").
- `build_entry_sheet.py`: optional `gbp_fields` (sheet "GBP fields"), `title`, `readme`; the ChatGPT sheet is now "Hub fields".
- intake (3.3 with 100 reviews and owner replies, dashboard screenshots, Manager access), measurement (GBP baseline rows), dev brief (GBP-related tickets), pack template (combined structure and GBP "why" paragraph).

Quality
- Re-verification now covers every "something on the site is wrong" finding (P1 and P2), on every page named, using `textContent` for hidden pop-ups. Two pilot P2 findings (English pop-up consent, two Facebook URLs) could not be reproduced and were removed.
- Step 0 reads the agreed scope and earlier agency recommendations; contradictions with earlier advice (pilot: UTM on GBP) and out-of-scope work are flagged in the run notes.
- Client-facing hygiene rules: no client staff names, no individual author names, no internal research methods as justification, no version history, time statements that respect opening hours. Step 4 searches for them.

Team
- Team guide v1.3: module overview, GBP access, Apify as connector or as a local MCP server in Claude Desktop (with config), Playwright, Claude in Chrome for the GBP dashboard, GBP troubleshooting.

## 1.2 - 2026-11-25

Changes after the teammate's review of the first pilot outputs.

Deliverables
- Implementation Pack and Developer Brief are Word documents (.docx) built with the new `scripts/build_docx.js`: agency brand (fonts, logo), client action points shaded Ahelon yellow with a legend under the title. Claude Docs are no longer the default.
- Clear audience split, stated in every run: Pack = the only client document; Developer Brief = developer; Hub Entry Sheet = internal, never sent to the client.
- The Pack opens with "Zašto ovaj profil": what Business Hub is, what the profile gives the client, what it does not do, why now (template in pack-template.md).
- Client decisions table has a "Što je to i zašto je važno" column with plain-language explanations (AI phone calls, GPTBot, feed terms, language, business name, copy variants); decisions that do not apply are left out.

Scope
- One-time setup instead of a monthly loop: baseline snapshot before the edit, quarterly review after about 3 months with a fixed checklist and a plan for the next quarter. Prompt testing only on request.
- build_entry_sheet.py: new "Baseline & review" sheet (default metric list or `baseline` from the spec); Prompt tracker only when `prompts` are given; Read me says the sheet is internal.

Quality
- Re-verification rule: every P1 / CRITICAL / high-severity finding is confirmed on the live rendered page before it enters a deliverable (pilot false positive: a correct email link reported as broken).
- Language: natural Croatian marketing vocabulary, established English terms kept (firewall, crawler, schema, footer, pop-up, screenshot, upload, CMS, Insights).
- Photos already published on the client's website or GBP need no separate consent.
- Lead gen intake asks what happens after an enquiry (who contacts the lead and how fast).

Team
- New references/team-guide.md (also delivered as .docx): what the skill delivers and to whom, prerequisites, Apify connector setup, Playwright in Claude Desktop, workflow, rules, troubleshooting.

## 1.1 - 2026-11-24

Changes after the first live pilot (Croatian lead gen client, financial services).

Workflow (SKILL.md)
- Step 0 now gathers existing material first: memory, agency deliverables, one homepage fetch. Routing questions are pre-filled; at most 3 are asked.
- New "Working constraints" section: tool-call budget, sandbox network limits, Apify memory cap, build order, what to do if the budget runs out.
- Eligibility gate: Persona inferred from visible Insights when no blue check shows; unlabelled profile type recorded as "unconfirmed".
- Full-page Overview screenshot required (Website access and Discovery topics sit below the fold).
- New guardrails: regulated categories, features the client is not eligible for (Agent builder on a non-US profile, ad-account prompts), website figures that contradict each other.
- House style: Pack in the client's language.
- Pilot notes now include tool calls per phase and proposed rows for the field observations log.

References
- platform-facts.md: Hub name inherited from GBP incl. slogan; blue check not always on Overview; Overview layout (Get started carousel, ads entry points); Agent builder visible on a non-US profile; new section 13 field observations log.
- intake-and-apify.md: pre-fill routing; full-page screenshot; GBP name check; staff photo consent; existing agency deliverables as intake item 18; Apify memory and dataset-reading rules; firewall proxy fallback; finding the GBP CID from the client's reviews link; new 3.7 Playwright site probe (schema, robots.txt, assets, firewall markers) and 3.8 photo contact sheet; Fact Sheet rules for internal contradictions, absolute claims and legally required price lists.
- profile-fields.md: new section 1b for regulated categories; bilingual category labels; business name handled as a decision, not a field; N/A policy fields are left empty.
- technical-audit.md: firewall detection signals (Imunify360, Wordfence, Cloudflare, Sucuri); checks for placeholder links, facts missing from visible text, duplicate social URLs, cross-page contradictions, stale years.
- model-modules.md: regulated services point to profile-fields 1b; secondary B2B pages; Agent builder on non-eligible profiles.
- measurement.md: check for an existing AI channel in GA4 before creating one.
- pack-template.md: client-language Pack; owner split for retainer developers vs agency CMS work; Persona inference; GBP name check; numbered open items.
- dev-brief-template.md: tickets DEV-PLACEHOLDER, DEV-HOURS, DEV-FORM-CONSENT, DEV-SOCIAL; Imunify360 firewall instructions; GPTBot range only after the client decision; blocked tickets marked.

Scripts
- build_entry_sheet.py: optional "notes" key per field pre-fills the Notes column.
