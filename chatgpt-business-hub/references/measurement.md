# Phase E: baseline and quarterly review

The default engagement is a one-time setup: enter the profile once, leave it alone unless a fact changes, and review it once after about 3 months. The review ends with a short plan for the next quarter. Recurring prompt testing is optional and only on request (section 6).

## Contents
1. Baseline capture (before the editing session)
2. GA4 attribution check
3. Reconciling Hub Insights with GA4
4. Quarterly review (about 3 months after the edit)
5. Change Log
6. Optional: prompt testing (only if the teammate or client asks)

## 1. Baseline capture

Before any profile edit, record in the "Baseline & review" sheet of the Hub Entry Sheet:
- Full-page screenshots of the live profile and every editor tab (no history is kept in the Hub).
- Overview: Insights tiles (Mentions, Profile views, Website clicks) for 7 and 28 days; Website access status and date; top five Discovery topics. Blank = "Below threshold / unknown", never 0.
- GA4: 28-day sessions and key events from the AI channel (section 2).
Date-stamp everything (YYYY-MM-DD).

GBP module: add these rows to the baseline (screenshot GBP Performance, 6 months): profile interactions, calls, website clicks, directions, searches and the top 10 search terms, rating and review count, owner reply rate (from Apify 3.3). Review them at the same quarterly review as the Hub.

## 2. GA4 attribution check

0. First check whether the property already has an AI channel (custom group, or a channel named "AI Assistant"/"AI assistants" in the acquisition report). If it does, verify its condition covers chatgpt.com and that it sits above Referral, and skip step 1.
1. Admin > Data display > Channel groups > copy the default group > add a channel "AI assistants" ABOVE Referral with condition: Session source matches regex `chatgpt\.com|chat\.openai\.com` (extend with `perplexity|gemini\.google|copilot\.microsoft|claude\.ai` if tracking all assistants).
   Why: ChatGPT adds `utm_source=chatgpt.com` without `utm_medium`, so tagged sessions show as `chatgpt.com / (not set)` and fall into Unassigned in the default grouping.
2. Annotation: 2026-10-08 to 2026-10-15, ChatGPT dropped UTM and referrer (OpenAI bug); clicks showed as Direct.
3. If the client runs a consent banner, GA4 undercounts unconsented visits; trends matter more than totals.
4. Key events: confirm purchase / generate_lead / form_submit are configured, otherwise sessions cannot be tied to value.

## 3. Reconciling Hub Insights with GA4

At baseline and at the review, put side by side: Hub Website clicks (28 d), GA4 AI-channel sessions (28 d), GA4 key events from that channel. Expect Hub clicks > GA4 sessions. Compare the ratio between the two dates, not the gap. A GA4 drop with stable Hub clicks points to tracking (UTM, consent, tag), not visibility.

Hub Mentions measure website citations (online) or location results shown (local). Unlinked brand mentions are not counted.

## 4. Quarterly review

About 3 months after the editing session (put the date in the Pack's "next steps" and in the team calendar). Fill the Review columns of the "Baseline & review" sheet, then:
1. Insights: Mentions, Profile views, Website clicks (7 and 28 d) against the baseline.
2. Discovery topics: classify each as On-target / Off-target / Missing. Off-target: tighten description and category, check that the homepage H1 and About page say the same. Missing: list the website pages or content that would cover the topic.
3. Profile accuracy: contact, hours, description, photos still match the website and GBP.
4. Website access status in the Hub.
5. GA4 AI channel: sessions and key events against the baseline.
6. Platform changes: re-check `platform-facts.md` VOLATILE sections, Business Agent availability in the client's country, ads, new profile fields, the feed market picker for ready-to-launch items; revisit decisions that said "review in 3 months" (e.g. AI phone calls).
7. Write a short plan for the next quarter (what to change on the site, in the profile, or nothing) and send it to the client.
Topics are aggregate themes, not prompts or intent data. Report them as directional.

## 5. Change Log

Kept in the "Change log" tab of the Hub Entry Sheet.

| Date | Change (profile field / website page / schema / feed / robots / GA4) | Old value | New value | Who | Why | Expected effect |
|---|---|---|---|---|---|---|

Every profile edit, policy page change, schema deploy, feed change and robots.txt change goes here, so shifts in mentions or traffic can be attributed during the beta.

## 6. Optional: prompt testing (only on request)

If the teammate or the client asks for it, build up to 10 prompts from the Fact Sheet, GSC queries, FAQ and competitor list (category, problem, comparison, trust, branded; in the buyers' language, no client slogans). Run each 3 times in a fresh Temporary Chat with memory and custom instructions off, record Cited / Mentioned / Absent and any wrong facts, once before the edit and once at the quarterly review. Pass them as `prompts` to `build_entry_sheet.py` so the Prompt tracker sheet is created.
