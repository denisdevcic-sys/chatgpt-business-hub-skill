# Business types and variables

Read in Step 1. Every run fixes the variables in section 1 first (pre-filled from Step 0, asked only if unknown), then applies the row of section 2 that fits, plus any rows of section 3 that apply. Hybrid businesses take the row that drives revenue and add the checks of the other rows.

## 1. Variables to fix before writing

| Variable | Why it changes the output | Where it is decided |
|---|---|---|
| Legal country and sales countries | Hub eligibility (local listings US-only; Business Agents for online businesses in the US and, since 2026-11-19, outside it), feed market gate, GBP verification | `platform-facts.md` s1, s6, s7 |
| Business model | Hub module: e-commerce feed, B2B clarity, lead gen / local | `model-modules.md`, `ecommerce-feed.md` |
| Physical presence | Storefront, office customers visit, service area only, or online only: decides GBP eligibility and Hub profile type | section 2, `gbp-module.md` |
| Number of locations, brands, legal entities | One Pack per profile; chains and franchises need ownership rules | section 3 |
| Profile and document languages | One language per profile; documents in their readers' languages | `language-and-markets.md` |
| Regulated category | Copy rules, licence wording, agent restrictions, review replies | `profile-fields.md` s1b, section 3 |
| Restricted category | Platform may decline or defer; GBP or ads policies may limit | section 3 |
| Website platform and who changes it | Ticket format (Shopify app, WordPress plugin, custom code), owner per ticket (in-house dev, retainer dev, agency through CMS, nobody) | `dev-brief-template.md` |
| Existing listings | GBP claimed / unclaimed / duplicates / none; Hub claimed / pending Persona | Step 1 gate, `gbp-module.md` s3, s9 |
| Price transparency | Whether prices or fee basis may appear in profiles is a client decision | `profile-fields.md` s1b |
| Audience | B2C or B2B, formal address, sensitive topics (debt, health, legal trouble) | `language-and-markets.md` s4 |
| Data available | GA4, GSC, GBP Performance, CRM: decides the baseline | `measurement.md` |
| Agreed scope | What the agency may do without a change request | Step 0 |

## 2. Business type rows

| Type | Hub route | GBP route | Watch out for |
|---|---|---|---|
| Pure e-commerce (no store) | Online business; feed (market gate); Business Agent possible if policy allows | Not eligible without in-person contact; do not create one for a warehouse | Delivery and return summaries must match policy pages; feed prices = site prices |
| E-commerce with stores (omnichannel) | Online business for the shop; stores are local listings (US only today) | One GBP per store; store codes; same brand name on all | Store hours vs online support hours; pickup/stock wording |
| SaaS / online service | Online business; B2B clarity module; agent possible | Only if a staffed office receives customers | Pricing page clarity, integrations, data location, trials |
| B2B services, agency, consultancy | Online business (website-led) | Office only if clients visit; otherwise none | ICP and engagement model in the description; case studies as proof |
| Lead gen / local service with an office | Website-led claim where allowed; record profile type | Core channel: categories, services, reviews, hours | Response time after enquiry; service area wording; NAP |
| Service-area business (plumber, mobile service) | Website-led | GBP with hidden address and service areas (no virtual offices) | Never invent an address; areas as regions customers know |
| Restaurant, café, hotel, shop | Local listing: US only today; elsewhere ready-to-launch | Core channel: menu/booking links, attributes, photos, special hours | Seasonal hours; third-party booking links vs own site |
| Clinic, dental, medical | Regulated; local listing rules | Practice listing plus practitioner listings only for public-facing professionals | Health claims, before/after photos, review replies must not confirm patient status |
| Legal, accounting, financial, insurance, credit | Regulated; agent must not give licensed advice | Practice listing; individual practitioner listings if they meet customers | Licence wording from the official decision; no outcome or time promises; fee basis only after decision |
| Real estate | Online or local depending on office | Agency office only; never listings for properties for sale or rent | Property URLs in profiles; agent vs agency names |
| Education, courses | Online service for online courses | Only for venues the business operates | Accreditation wording; dates and prices change often |
| Multi-location chain / franchise | One claim per location (US local today) | One GBP per location; franchisor/franchisee ownership agreed in writing | Name consistency, store codes, central vs local photos and replies |
| Marketplace, aggregator, comparison site | Online business; policy may scrutinise | Usually none | Do not claim partners' data as own; clear role ("we compare", "we sell") |
| Manufacturer selling through distributors | Online business; B2B module; feed only for direct sales | Factory or showroom only if visitors are received | Where-to-buy page; distributors' listings are theirs |
| Nonprofit, public institution | Online business if eligible; category may be missing | Public offices that receive visitors | Opening hours per department; no promotional tone |
| Personal brand, freelancer, creator | Online business if a website exists | Only with a real address where clients meet | Personal address privacy |
| Multi-brand group | One profile per brand | One GBP per brand location; brands inside a store only as departments if Google's rules allow | Which brand owns the website and the reviews |

## 3. Cross-cutting conditions

Regulated categories (finance, credit, insurance, legal, health, pharma): apply `profile-fields.md` section 1b to every field, GBP description, services and review replies. Business Agents must not give advice that legally requires a licence and must not ask for financial or health data; prepare an agent only as information about the company's services, and recommend "not now" unless the client's compliance owner signs it off.

Restricted categories (alcohol, tobacco and vaping, gambling, cannabis/CBD, weapons, adult, crypto, payday loans): OpenAI may decline or defer categories, and Google ads and listing policies add limits. Check eligibility on screen first and say plainly when a feature is unavailable; never work around a policy.

Sensitive audiences (debt, health, legal trouble, addiction): neutral wording that does not imply the reader's situation, no shaming, reply templates that reveal nothing about a person's case.

Multiple legal entities across countries: one claim per entity with its own verification; never reuse one country's legal details for another.

New businesses without reviews or history: profiles still help with accuracy; do not promise visibility; review request process from the first client.

Businesses with conflicting website facts: Phase B decides; nothing conflicting enters any profile.
