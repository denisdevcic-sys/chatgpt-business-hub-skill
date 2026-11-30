# Languages and markets

Last verified: 2026-11-30. Confidence labels as in `platform-facts.md`. Read this in Step 1, before any copy is written. Language and country are separate questions: a feature can be blocked by the business's country (eligibility) while the language only changes how copy is written and how it is shown.

## 1. What the platforms do with language

| Platform behaviour | Confidence |
|---|---|
| ChatGPT Business Hub editor, field labels and the category dropdown are in English. | HANDS-ON (pilot runs from non-English markets) |
| The Hub holds ONE description (300 characters). OpenAI has not documented separate descriptions per language or whether a profile supports more than one language. | UNVERIFIED (not in the Help Center as of 2026-11) |
| ChatGPT answers in the user's language and can restate profile facts in that language; how the profile card itself is displayed to users in other languages is not documented. | HANDS-ON / UNVERIFIED - test on screen (section 5) |
| Categories are a fixed English list; some service businesses reported that no fitting category existed at launch. | HANDS-ON |
| Insights "Discovery topics" may appear in English even for non-English profiles. | HANDS-ON - record what the screen shows |
| Feature availability (local listings, feeds, Business Agents) depends on the business's country and type, not on the profile language. | OFFICIAL |
| Google Business Profile: one listing per real location; the business name is the same for all users; categories are shown in the user's language automatically. | OFFICIAL |
| GBP description, services, updates and owner replies are shown as written; Google may offer a machine translation to users with another language. | HANDS-ON |
| GBP reviews can be in any language; reply in the reviewer's language. | Practice |

What this means: profile copy in a non-English language works, but anything typed into a picked field (category) is English-only, and nothing is gained by mixing two languages inside a 300-character description.

## 2. Deciding the profile language (one per profile)

Ask in this order and stop at the first clear answer:

1. Who asks ChatGPT or searches Google for this business, in which language? (Customers, not headquarters.)
2. Which language does the commercial website serve at its root or main market folder?
3. Which language does the business already use on GBP and in reviews?
4. Is there a legal or brand requirement (official language rules, regulated wording that exists only in one language)?

Default outcomes:

| Situation | Hub description | GBP description |
|---|---|---|
| Domestic business, one language (most local and lead gen clients) | Local language | Local language |
| Domestic business, many foreign customers (tourism, hospitality, medical tourism, expat services) | Local language if most enquiries are local; English if most bookings come from abroad | Local language; one short English sentence only if it fits in 750 characters and the website has an English version |
| Export e-commerce or B2B selling mainly abroad | English (or the main export market's language) | GBP only for real locations; local language of that location |
| SaaS / online service with international customers | English | Usually no GBP unless there is a staffed office customers visit |
| Officially multilingual country (BE, CH, CA, LU, FI, ES regions) | Language of the largest customer group; record the choice as a client decision | Language of the location's region; bilingual only where the business itself uses both on site and signage |
| International group with country entities | One profile per entity that is claimed and verified separately; each in its market's language | One GBP per location in the local language |

Always record the choice as a client decision with the reason, and offer the second-language variant in the Pack when the choice was close.

## 3. Multiple languages, multiple countries, multiple brands

- One Hub profile is one business. Do not try to serve several languages from one 300-character description; if markets differ that much, check whether separate legal entities or websites justify separate claims.
- Multi-location businesses claim each location separately; central management across brands is not available (third-party reports, Nov 2026). Local listings are claimable only in the US for now.
- Website URL for the Hub: the commercial root, or the language/market folder only if that is where customers buy. The website must expose language versions with correct `hreflang`, and the NAP and legal details must match across language versions.
- GBP: never create a listing per language. A location in a bilingual area keeps one listing; its name stays as on the signage.
- Each additional language version of the website is a source ChatGPT and Google read: contradictions between language versions (prices, hours, claims) count as entity conflicts in Phase B.

## 4. Document languages (separate from the profile language)

| Deliverable | Language |
|---|---|
| Implementation Pack | The client contact's working language |
| Developer Brief | The developer team's working language |
| Entry Sheet | Labels in English (they mirror the English editor); values in the profile language |
| Review reply templates | The language reviews are written in; one set per language if reviews come in several |

Formal address follows the client's brand guide. Common defaults when there is none: Croatian, Slovenian, Serbian, Czech and Slovak "vi"/"Vi" plural forms; German "Sie"; French "vous"; Italian "Lei"; Spanish "usted" for regulated or B2B, "tú" only if the brand already uses it; Dutch "u" for regulated, "je" if the brand uses it. Write natively, the way a marketer in that market talks, and keep the established English technical terms that market uses (firewall, crawler, schema, footer, CMS, pop-up, screenshot).

Language notes the skill has learned:
- Croatian: standard Croatian forms, never Serbian (postotak, tjedan, tisuća, uvjeti, sigurnost). Do not translate established terms literally (no "vatrozid" for firewall).

Add a line here when a run teaches a new language rule.

## 5. On-screen language checks (record in the run notes)

1. Editor language and category labels: English only, or localised?
2. After saving a non-English description, does the field keep diacritics and count them as one character (`check_description.py` counts NFC)?
3. Ask ChatGPT about the business once in the profile language and once in English: does the profile card show the description as written, translated, or not at all?
4. Discovery topics: which language?
5. GBP: does the dashboard offer a description per language (it should not); do services keep the local text?

Log each observation as a dated row in `platform-facts.md` section 13.
