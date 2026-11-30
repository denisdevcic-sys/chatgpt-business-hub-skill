# Output templates

A full run produces three deliverables. Each has one audience, so nobody wades through the others' material.

| Deliverable | Audience | Format | Built from |
|---|---|---|---|
| 1. Implementation Pack | Client decision-maker (the only document the client receives) | .docx in the client's language via scripts/build_docx.js, agency brand, client actions in yellow | This template |
| 2. Developer Brief | Client's web developers / hosting | .docx via scripts/build_docx.js, in the dev team's language | dev-brief-template.md (only tickets the audit found and re-verified) |
| 3. Hub Entry Sheet | Agency person entering the profile; baseline and quarterly review; INTERNAL, never sent to the client | .xlsx via scripts/build_entry_sheet.py | Phase C values, decisions, baseline, open items, dev task list |

Values appear once at their source and are referenced elsewhere: profile copy lives in the Pack (for approval) and is copied verbatim into the Entry Sheet; developer instructions live only in the Brief, and the Pack lists their IDs.

## Implementation Pack

With the GBP module the Pack covers both profiles in one document (title e.g. "ChatGPT i Google profil - Implementacijski paket"). Order: Zašto ovi profili (ChatGPT + Google), Sažetak, Vaše odluke (Hub and GBP decisions together), Usklađenost podataka, Tekst za ChatGPT profil, Google profil (what changes, field table with proposed values, reviews), Prijedlozi za web (agency CMS), Tehničke izmjene (developer ticket IDs), Što slijedi, Otvorene stavke, Prilozi (Fact Sheet with sources, review reply templates). GBP "why" paragraph to adapt:

> Google profil (Google Business Profile) je ono što ljudi vide kad vas traže na Googleu i Google Mapsu: ime, ocjena, recenzije, radno vrijeme, telefon i fotografije. Iz njega podatke preuzimaju i AI odgovori: ChatGPT Business Hub preuzeo je ime upravo s Google profila, a Googleovi AI odgovori čitaju profil i recenzije. Zato prvo uređujemo Google profil, pa ChatGPT profil.

Write the Pack in the client's language (Croatian clients: Croatian, formal "vi"), with the headings below translated, in natural marketing language: keep English terms where Croatian marketers use them (firewall, crawler, schema, footer, pop-up, screenshot, upload, CMS, Insights).

Yellow highlighting (`"action": true` in the build_docx spec) marks exactly what the client must do: the "Vaš odgovor" column of the decisions table, client rows in Open items, client cells in the consistency table, the copy-approval box, and the one summary bullet "Što trebamo od vas". Nothing else is yellow, so the client can find every task by scanning for yellow. The legend sits under the title. Use these headings in this order. Tag each action with its owner: [Agency], [Client], [Client dev]. When the client's developer is on a retainer and the agency edits content through the CMS, split owners per task: template, server and plugin work = [Client dev]; page text = [Agency]. Tag each item that needs sign-off with [Approval]. Keep tables where shown; elsewhere short prose. Replace every unknown with `[MISSING - VERIFY WITH CLIENT]`.

---

# ChatGPT Business Hub - Implementation Pack: [Client]

Prepared: [YYYY-MM-DD] | [Agency] (agency name only, no individual author) | Platform facts verified: [date from platform-facts.md]
Business model: [E-commerce / B2B / Lead gen-local] ([sub-type]) | Profile type: [online business / local location] | Profile language: [hr / en]
Status snapshot: Profile editing [Yes / Pending Persona / Not claimable yet - prepared] | Insights [Yes/No] | Product feed [Uploaded / Ready - waiting for market / N/A] | Business Agent [Eligible / Not available in country yet - prepared / N/A]

## 1. Why this profile ("Zašto ovaj profil")
Always first. Adapt the numbers and specifics to the client; keep the four points and the honest line. Croatian template:

> ChatGPT Business Hub je OpenAI-ov alat (beta od studenog 2026.) kroz koji tvrtka preuzima i uređuje svoj službeni profil u ChatGPT-u. Profil sadrži podatke koje ChatGPT prikazuje kad korisnicima spominje tvrtku: opis, kategoriju, kontakt, adresu, radno vrijeme i fotografije.
> Što profil donosi:
> - Točni službeni podaci: [što je trenutno na profilu, npr. ime i adresa preuzeti s Google profila, neprovjereni opis]. Preuzimanjem vi određujete što korisnici vide.
> - Uvid u vidljivost: Insights pokazuju koliko vas ChatGPT spominje, koliko ljudi otvori profil i klikne na web te za koje teme vas prikazuje. [Brojke iz baseline snimke.]
> - Provjera pristupa webu: Hub pokazuje može li ChatGPT čitati vaš web.
> - Osnova za nove mogućnosti: oglasi i Business Agent [dostupnost za zemlju klijenta].
> Što profil ne radi: ne jamči više spominjanja ni bolje mjesto u odgovorima; OpenAI navodi da ni oglasi ne utječu na neovisne odgovore.
> Zašto sada: [ChatGPT vas već spominje X puta u 28 dana / profil prikazuje netočno ime...]. Ovo je jednokratno postavljanje; pregled radimo za otprilike 3 mjeseca.

## 2. Summary (status table + 5 bullets max)
Status table (profile claimed, Persona, Insights numbers, robots.txt, firewall, Business Agent, feed), then bullets: what we do, what we need from you (yellow), what the developer does, what the agency does in the CMS, what happens next.

## 1. Phase A - Access, legal and pre-edit audit

### 1.1 Access and verification
Checklist table: Item / Status / Evidence / Owner
- Agency access works from individual ChatGPT accounts
- Claim approved
- Persona approved (blue check visible; if Insights show numbers but no badge is visible, record "approved - inferred from Insights" and confirm on the public profile)
- Profile type recorded (online / local)
- Other brands or locations needing separate profiles (list)
- Business name on profile is exact (it cannot be edited); compare it with the GBP name and flag slogans

### 1.2 Client decisions required [Approval]
Own section in the Pack ("Vaše odluke"), right after the summary. Table: # / Decision / What it is and why it matters / Options / Agency recommendation / Client answer (yellow). Include only decisions that apply. Plain-language explanations to adapt:
- AI phone calls: Businesses in ChatGPT Terms (4.1) allow an AI assistant to call the business on the listed number on a user's behalf, e.g. to ask about an appointment or opening hours; a staff member talks to the AI. Opt-out is on a separate OpenAI page, not in the Hub. Availability per country is not documented.
- GPTBot: OpenAI's crawler that collects public web content to train future models. Not the same as OAI-SearchBot, which reads the site for ChatGPT search and stays allowed either way. Blocking GPTBot does not affect search visibility.
- Product feed terms (e-commerce only): uploading a feed accepts the feed clause of the Terms (licence to use product data); state what is licensed.
- Profile language: the Hub holds one description.
- Business name / GBP name (when the inherited name is wrong): the Hub name comes from GBP and cannot be edited in the Hub; the fix is GBP first, then OpenAI Support.
- Copy choices that depend on the client (e.g. mentioning the fee basis): what each variant says and why we recommend one.

### 1.3 Baseline capture
Checklist with dates: screenshots, Insights (7/28 d), Discovery Topics, Website access status, GA4 baseline. (Internal detail; in the client Pack one line in "Next steps" is enough.)

### 1.4 Website access audit
Table: Check / Result / Evidence / Fix / Owner (from technical-audit.md section 1). Developer fixes: list ticket IDs from the Developer Brief.

## 2. Phase B - Entity consistency audit
- Fact Sheet (condensed; full version in appendix)
- Mismatch table: Field / Website / Schema / GBP / Hub now / Hub planned / Severity / Action / Owner
- "Fix before Business Hub edits" list (CRITICAL items only)

## 3. Phase C - Batch-ready profile copy [Approval]

### 3.1 Website URL
Value + checks passed (final URL, no redirects, no UTM).

### 3.2 Category
Recommended (exact dropdown label to confirm on screen) + 2 fallbacks + reason. Reminder: suggestion chips replace the category.

### 3.3 Business description
- Recommended version + "Count: N / 300 - checker PASS"
- Variant B + count + checker result
- Variant C (second language, if relevant) + count + checker result
- Claim -> Source table

### 3.4 Contact, location and hours block
Copy-paste block from profile-fields.md section 5.

### 3.5 Delivery policy summary
Sentences + source URLs, or N/A with reason.

### 3.6 Return / refund / cancellation policy summary
Sentences + source URLs, or N/A with reason.

### 3.7 Logo, cover and gallery brief
Table: Slot / Photo / Note. Use photos already published on the client's website or GBP (no separate consent needed); originals in higher resolution are optional.

### 3.8 Editing session protocol
The 7-step protocol from profile-fields.md section 8. The values above are also in the Hub Entry Sheet, in entry order, for copy-paste.

## 4. Phase D - [Model] module
- E-commerce: market picker result, route (Shopify / converted feed), validator summary, Feed readiness table (Uploaded / Ready - waiting for market), Issues QA steps.
- B2B: commercial clarity audit table, page-gap table, schema table.
- Lead gen / local: NAP/LocalBusiness table, service-area actions, conversion path checks, schema table.
- Business Agent: full module (eligible e-commerce / online service, US or non-US since 2026-11-19, client decision to publish), ready-to-launch prep (escalation contacts + website gaps from the 15 test questions), or one line (N/A).

## 5. Next steps ("Što slijedi")
- One line: this is a one-time setup; the profile changes only when a fact changes.
- Numbered order of work: client decisions, P1 developer tickets and agency CMS texts, baseline snapshot, one editing session and a check of the public profile, P2 tickets.
- Quarterly review in about 3 months (month and year): the checklist from measurement.md section 4, ending with a plan for the next quarter. Include re-checking the feed market picker and agent availability for ready-to-launch items.

## 6. Open items
Every `[MISSING - VERIFY WITH CLIENT]` collected in one table: # / Item / Who / Due. Number them (O-01...), client rows first and yellow, and say in the lead which ones block the editing session.

## 7. Website changes requested from your developers
One table: Ticket ID / Title / Priority / Why it matters (one line). Details are in the Developer Brief.

## Appendix
- Full Fact Sheet with sources
- Feed QA report (if run)
- Sources and verification date

---

Internal run notes (send in chat to the teammate, NOT in the client document):
- Inputs used and inputs missing
- Steps skipped and why
- Facts in platform-facts.md that looked different on screen (feed back to the skill owner)
- Time taken per phase
