# ChatGPT Business Hub + Google Business Profile skill for Claude

A Claude skill that takes an agency or in-house marketer from "the client gave us access" to a finished, verified setup of the client's **ChatGPT Business Hub** profile (Businesses in ChatGPT) and the **Google Business Profile** it inherits its name from. It audits the website and both profiles, resolves conflicting facts, writes profile copy that passes the platforms' limits and rules, and produces the documents each audience needs.

> Unofficial. Not affiliated with OpenAI or Google. Businesses in ChatGPT is in beta and changes weekly; every platform fact in this skill carries a confidence label and a "last verified" date, and the skill re-checks volatile facts when they are older than 45 days.

## What it produces

| Deliverable | Audience | Format |
|---|---|---|
| Implementation Pack | The client (the only document they receive) | .docx, client actions highlighted |
| Developer Brief | The client's web developer | .docx, one ticket per fix, with evidence and "done when" criteria |
| Entry Sheet | The person entering the profiles | .xlsx: Hub and GBP fields in entry order with live character counts, decisions, dev tasks, baseline and 3-month review, change log |

The Pack explains why the profiles matter, the findings, the decisions the client must make (each with a plain-language explanation), approved profile copy, GBP fixes, review reply templates and a one-time setup plan with a quarterly review.

## What it covers

**ChatGPT Business Hub:** access and Persona verification, website access for OpenAI crawlers (robots.txt, firewalls such as Imunify360, Wordfence, Cloudflare), entity consistency across website, schema, GBP and Hub, 300-character description checks, category choice, product feeds (with a market gate for non-US stores), Business Agents (eligibility, policy limits, regulated categories), baseline and review.

**Google Business Profile:** access model, name guideline fixes, categories, 750-character description, services, links and UTM policy, hours and special hours, photos, reviews (reply rules and templates, compliant review requests), the end of GBP Q&A and Ask Maps, name change procedure, creating a new profile.

**Any business, market and language:** a variables checklist and rows for e-commerce, omnichannel, SaaS, B2B services, local services, service-area businesses, hospitality, healthcare, legal and financial services, real estate, education, chains and franchises, marketplaces, manufacturers, nonprofits, personal brands and multi-brand groups, plus regulated, restricted and sensitive-audience categories. A languages and markets guide covers how both platforms handle language, choosing one profile language, international and multilingual businesses, multiple legal entities, document languages and formal address.

## Built-in guardrails

- No invented facts: every value traces to a source; unknowns become `[MISSING - VERIFY WITH CLIENT]`.
- No hype, rankings or guarantees; regulated categories get stricter copy rules (licence wording from the source, no outcome or time promises).
- Every "something on the site is broken" finding is re-verified on the live page before it ships.
- Client-facing hygiene: no staff or author names, no internal research methods as justification, time statements that respect opening hours.
- Legal items (AI phone calls, crawler training access, feed terms, Business Agents) are presented as client decisions, never decided by the agency.
- One approved editing session per profile; fixes go to the source first (website, GBP), then the Hub.

## Requirements

- Claude with code execution and file creation enabled (claude.ai, Claude Desktop or Claude Code).
- Recommended: [Apify](https://apify.com) (connector or local MCP server) for website and GBP crawls, and a browser tool (Playwright MCP in Claude Desktop, or Claude in Chrome) for live checks.
- Node.js and Python 3 are used by the bundled scripts inside Claude's sandbox.

## Install

- **Claude apps:** download the packaged `.skill` file from Releases (or zip the `chatgpt-business-hub` folder) and upload it in Claude's Skills settings.
- **Claude Code:** copy the `chatgpt-business-hub` folder into `~/.claude/skills/` (or your project's `.claude/skills/`).

## Use

```
/chatgpt-business-hub ChatGPT Hub and Google profile for Example Ltd, https://example.com. We have admin access in the Hub and Manager access on GBP.
```

```
/chatgpt-business-hub Google Business Profile audit for Example Dental, https://example-dental.com
```

Attach what you have: a full-page screenshot of the Hub Overview, GBP dashboard screenshots, the sitemap, and existing work for the client (strategy, technical audit, GA4/GSC exports). The skill asks at most three questions, then delivers the intake checklist with Apify configs, and the three documents once the inputs are in.

## Configure your branding

Edit `brand.json` (agency name, fonts, action colour, logo). If you have a brand skill installed (for example `youragency-brand`), the skill uses it instead.

## Repository structure

```
chatgpt-business-hub/
  SKILL.md                     workflow, routing, guardrails
  CHANGELOG.md
  brand.json                   agency branding for the .docx builder
  references/
    platform-facts.md          dated platform rules with confidence labels + field observations log
    business-matrix.md         variables and business-type rows
    language-and-markets.md    languages, international and multilingual cases
    gbp-module.md              Google Business Profile module
    intake-and-apify.md        intake checklist, Apify configs, Playwright probes, Fact Sheet
    profile-fields.md          field rules, description formulas, regulated copy rules
    technical-audit.md         crawler access, firewall, entity audit, schema
    model-modules.md           B2B, lead gen/local, Business Agents
    ecommerce-feed.md          feed market gate, mapping, QA
    measurement.md             baseline, quarterly review, GA4
    pack-template.md           client Pack structure
    dev-brief-template.md      developer tickets and snippets
    team-guide.md              setup and workflow for the people running the skill
  scripts/
    check_description.py       Hub (300) and GBP (750) description checker
    build_docx.js              branded Pack and Brief builder with action highlighting
    build_entry_sheet.py       Entry Sheet builder
    validate_feed.py           product feed QA
    convert_gmc_feed.py        Google Merchant Center feed to OpenAI format
```

## Keeping it current

Both platforms change often. Each run ends with internal notes listing anything on screen that contradicted `references/platform-facts.md`; add those as dated rows to section 13 of that file. Facts are promoted to the main tables once seen twice or confirmed by the platform. Pull requests with dated, sourced observations are welcome.

## License

MIT - see

## Author

Denis Devčić - growth marketing and SEO.
