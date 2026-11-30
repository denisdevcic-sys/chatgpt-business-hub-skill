# Team guide: ChatGPT Business Hub and Google Business Profile skill (v1.4)

For the people who run this skill. Replace [Agency] with your agency name in `brand.json`.

## 1. What the skill does

It sets up a client's ChatGPT Business Hub profile and audits, fixes or creates the Google Business Profile (GBP) the Hub inherits its name from. One audit, one Fact Sheet and one client Pack cover both. The engagement is a one-time setup with a review after about 3 months.

| Situation | What the skill does |
|---|---|
| Hub, client has a GBP (most common) | Both profiles: GBP first (name, categories, description, services, reviews), then the Hub |
| GBP only | GBP audit and optimisation, no Hub sections |
| No GBP | Recommendation and steps to create one; the client verifies |

It adapts to the business type (e-commerce, SaaS, B2B, local services, practitioners, chains, regulated categories...) and to languages and markets (`references/business-matrix.md`, `references/language-and-markets.md`).

## 2. Who gets what

| Document | Audience | Format | Note |
|---|---|---|---|
| Implementation Pack | Client | Word (.docx), agency brand | The only document the client receives. Client actions are highlighted. |
| Developer Brief | Client's web developer | Word (.docx) | Sent directly or through the client, so the same hygiene rules apply. |
| Entry Sheet | Agency (internal) | Excel (.xlsx) | Hub fields and GBP fields for entry, baseline, review, change log. Never sent to the client. |

## 3. Before you start

- Hub: the client claimed the profile and invited the agency.
- GBP: the agency has the Manager role; the client stays the owner. Never ask for the client's Google password.
- Claude: code execution and file creation on, web search on.
- Apify connected (website and GBP crawl), see section 4.
- A browser for Claude: Playwright in Claude Desktop or Claude in Chrome.
- Optional: your agency brand skill, or edit `brand.json` once.
- The agreed scope with the client at hand: the skill flags work outside it.

## 4. Apify and browser setup

### A) Apify as a connector (Claude web and desktop)

1. Use the agency's Apify account. A paid plan avoids the free plan's memory cap on parallel runs.
2. In Claude, open Settings, Connectors. Find Apify in the directory and connect it, or add a custom connector with `https://mcp.apify.com`.
3. Sign in to Apify and approve access, then check the connector is enabled in a new chat.

### B) Apify and Playwright as local MCP servers in Claude Desktop

Needs Node.js (LTS). Copy the agency Apify token from Apify Console (Settings, API & Integrations); put it only in the config file, never in a chat. In Claude Desktop open Settings, Developer, Edit Config and add to `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "playwright": { "command": "npx", "args": ["@playwright/mcp@latest"] },
    "apify": {
      "command": "npx",
      "args": ["-y", "@apify/actors-mcp-server"],
      "env": { "APIFY_TOKEN": "YOUR_AGENCY_APIFY_TOKEN" }
    }
  }
}
```

Restart Claude Desktop. Use either the connector (A) or the local Apify server, not both in one chat.

### C) Claude in Chrome

Does what Playwright does, in your own Chrome. Useful for GBP: while you are signed in to Business Profile, Claude can read fields the public crawl cannot see (services, opening date, attributes, Google's suggested edits). Nothing is changed without your confirmation.

## 5. Workflow

1. Start: "/chatgpt-business-hub ChatGPT Hub and Google profile for [Client], https://... We have admin access in the Hub and Manager on GBP." For GBP only: "Google Business Profile for [Client]".
2. Attach: a full-page screenshot of the Hub Overview (Website access and Discovery topics sit below the chart), GBP Edit profile and Performance (6 months) screenshots, the XML sitemap, and existing work for the client (strategy, technical audit, keyword and competitor research, GA4 and GSC exports, agreed scope).
3. Answer at most 3 questions and the intake checklist.
4. Claude crawls the site and GBP (Apify) and checks schema and robots.txt (browser).
5. Claude builds the three documents. Before sending, open every page a "something is broken" finding names and check it yourself.
6. Send the Pack to the client and the Developer Brief to the developer.
7. After the client's answers: baseline first, then the GBP name change alone, then the other GBP fields, then (once the new name is live) OpenAI Support for the Hub name and the Hub entry session. Everything from the Entry Sheet.
8. Calendar the review in 3 months: Hub Insights, GBP Performance and reviews, profile accuracy, website access, GA4. End with a plan for the next quarter.

## 6. Rules for every client

- Client and developer documents: no client staff names, no individual author names, no internal research methods as justification, no internal version history.
- Time statements respect opening hours and are never guarantees.
- Do not contradict earlier agency recommendations without saying why.
- Business Agents: never open, edit or publish one, and never connect an ad account, without a written client decision. Regulated categories need a compliance sign-off.
- GBP name = the real-world name, no slogan. Changed alone and first; the Hub inherits it.
- Reviews: replies reveal nothing about a person's case; review requests go to every client, never with incentives.
- Regulated categories: no outcome, time or success-rate promises; licence wording exactly as the source states it.
- One language per profile; documents in their readers' languages.
- Photos already on the client's website or GBP can be used without separate consent.

## 7. Troubleshooting

| Problem | Fix |
|---|---|
| Apify memory limit exceeded | Wait for the previous run or ask Claude to start it with less memory. |
| Crawl returns a bot check page (Imunify360, Cloudflare) | Claude retries through a residential proxy; the blocked run is evidence for the firewall ticket. |
| GBP crawl lacks services, opening date or attributes | Expected. Attach Edit profile screenshots or use Claude in Chrome while signed in. |
| Profile "under review" after a name change | Normal for a few days. Change nothing else meanwhile; video re-verification is done by the client. |
| Claude stops mid-run | Type "continue". The skill builds documents in order and knows where it stopped. |
| Claude cannot download images | Expected: the sandbox cannot reach client sites. You get verified image URLs and a contact sheet. |

## 8. Feedback

Each run ends with internal notes: what differed on screen from `platform-facts.md`, what had to be corrected, what was out of scope, and tool calls per phase. Send them to the skill owner and add dated rows to `platform-facts.md` section 13.
