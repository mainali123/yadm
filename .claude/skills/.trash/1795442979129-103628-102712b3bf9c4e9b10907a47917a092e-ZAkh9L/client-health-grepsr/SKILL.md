---
name: "client-health-grepsr"
description: "Short, regular client health report for Grepsr VPs and Account Managers, built only from HubSpot (records, notes, emails, calls, meetings, tickets) and the Jira MC board, over the last 6 months unless specified."
---

# Client Health Check: Grepsr

A **short, scannable** health report for one Grepsr client, made to be read regularly by **VPs** (Snapshot, about 30 seconds) and **Account Managers** (Detail, about 2 minutes). Built only from **HubSpot** and the **Jira MC board** (never the Del board).

**Brevity is a requirement, not a preference.** If people have to scroll and wade through it, they won't read it.

## Non-negotiable rule: no invented facts

- **Only two sources are allowed:** HubSpot and the Jira MC board. Don't use general knowledge, web search, memory, earlier chats, other connectors, or assumptions.
- **Every fact must be traceable** to a HubSpot ID or a Jira key. Keep that mapping while you work so the final check can verify it, but **don't print the IDs in the report**. A fact that can't be traced is dropped.
- **Never fill gaps.** Missing values are `Not recorded`. Don't estimate, round, assume or extrapolate.
- **Report what the record says.** A statement isn't upgraded ("client is unhappy") unless the record states it.
- **Names are written exactly** as they appear in HubSpot or Jira.
- **Analysis is labelled.** The health score, RAG ratings, risks, opportunities and actions are judgements based on the facts. Mark them with ⓐ and never present them as facts.
- **Numbers** are copied or calculated from the records, in the currency recorded.
- If the user asks where a point came from, give the HubSpot ID or Jira key on request.

## 0. Look-back window (strict)

- **Default: exactly 6 calendar months back from today's date.** Window start = today minus 6 calendar months, same day of the month (e.g., today 2 Nov 2026 gives a start of 2 May 2026; if that day doesn't exist, use the last day of the month). Window end = today. Get today's date from the system; never assume it.
- **Use a different window only if the user states one explicitly** (e.g., "last 3 months", "since Jan 2026"). Don't ask about it.
- Apply the **same exact dates** to every HubSpot and Jira query. Don't use relative offsets like `-180d`.
- Data from before the window is used only to classify a project as Existing. Issues still open that were raised before the window are marked `Carried over`, and only raises inside the window are counted.

## 1. Inputs

- **Client name:** required; ask if not given (plus the domain if the name matches more than one company).
- **Output:** a living doc with Claude Docs by default (downloads as Word or PDF).
- Detect the HubSpot **payment pipeline** and **sales pipeline**, and the Jira **MC** project key and how it identifies the client. Ask only if detection fails; never guess.
- If HubSpot or Jira isn't connected, say so, run with what's available, and show the affected numbers or sections as `Not available`.

## 2. HubSpot data collection (all filtered to the window)

1. Call `get_user_details`, `get_organization_details` and `discover_hubspot_schema` (to find custom objects).
2. Find the company with `search_crm_objects`. If several match, ask which one.
3. Get the associated records and keep their IDs:
   - **Contacts:** role, last activity
   - **Deals** split by pipeline:
     - Payment pipeline: realized revenue (amounts, dates, overdue items)
     - Sales pipeline: deals created, won, lost or moved
   - **Tickets:** subject, description, priority, status, dates
   - **Line items, invoices, subscriptions, NPS/CSAT**, if they exist
4. **Conversations: read the full content.** That means notes (body), emails (full body plus direction), calls (notes, outcome, transcript if stored), meetings (notes, outcome) and relevant tasks. The HubSpot Conversations inbox is not included.
5. Use `query_crm_data` for monthly totals and counts.

## 3. Jira data collection (MC board only)

1. Call `getAccessibleAtlassianResources` once. Find the MC project; **exclude the Del board entirely**.
2. Use `searchJiraIssuesUsingJql`: `project = <MC key> AND (created >= "<start>" OR updated >= "<start>" OR resolved >= "<start>")`, plus a client filter. Try, in order: a client field, label or component, then the epic, then `text ~ "<client>"` (keeping only issues that really refer to this client).
3. For each issue: key, summary, description, status, priority, created and resolved dates, epic or component, and all comments inside the window (`listJiraIssueComments`).
4. Map issues to projects by epic, component or label. A match made from text only is marked ⓐ.

## 4. Analysis (done in the background, not printed in full)

Read everything, then work out:

- **Projects:** New (first discussed in the window) or Existing (a record shows earlier activity); `Unclear` otherwise
- **Issues:** de-duplicate across HubSpot and Jira (the same problem on the same project counts once). Times raised = recorded raises or chasers inside the window. Status: Resolved, Open, In progress, Recurring or Carried over, as recorded
- **Revenue:** payment pipeline (realized) and sales pipeline (deals), **always kept separate and never added together**
- **Significant updates only** (everything else is left out):
  - A new or changed project
  - An issue first raised, escalated, recurring or resolved
  - A deal won, lost or created
  - A payment received, delayed or overdue
  - A renewal, pricing or SOW discussion
  - A change of key contact
  - A clear change in the client's tone
  - A promise made, met or missed
- **Health score ⓐ:** areas and weights

| Area | Weight | Red flags |
|---|---|---|
| Revenue and renewal | 30% | Falling or late payments; renewal within 90 days with no open deal |
| Engagement | 20% | No two-way contact in 30–60 days; client emails unanswered |
| Support and quality | 20% | Rising or recurring issues; P1s still open |
| Relationship | 15% | Only one contact; champion inactive or gone |
| Sentiment | 15% | Negative tone in the records; promises missed |

Green = 100, amber = 60, red = 20; overall = weighted sum. An area with no data is shown as `No data`, and the other areas are re-weighted.

## 5. Output: strict format and length

Title: `Client Health: <Client> · <Mon YYYY>–<Mon YYYY>`
The first line under the title: `As of DD Mon YYYY · Sources: HubSpot + Jira MC · ⓐ = analysis`

### Part A: Snapshot (for VPs; must fit on one screen)

1. **Health:** `🟢/🟡/🔴 <score>/100: <one-line verdict, ≤15 words>` ⓐ
2. **Key numbers:** one table with 1 row and 5 columns:
   | Realized revenue (window) | Open pipeline | Open issues | Recurring issues | Last client contact |
3. **Watch-outs ⓐ:** at most 3 bullets, each ≤15 words, ending with a date in brackets
4. **Opportunities ⓐ:** at most 2 bullets, each ≤15 words
5. **Next actions ⓐ:** at most 3 bullets, each ≤12 words; the owner is named only if they're the HubSpot owner on record

### Part B: Detail (for Account Managers)

6. **Monthly summary**
   - One line heading per month, oldest first
   - **At most 3 bullets per month, each ≤20 words**, significant updates only, each ending with `(DD Mon)`
   - A month with nothing significant gets one line: `No significant updates.`
7. **Projects and issues:** one table, at most 8 rows (sorted by open issues; the rest are grouped as "Other")
   | Project | New/Existing | Open issues | Times raised | Status |
8. **Revenue:** one compact table, with the two pipelines in separate columns and never summed
   | Month | Realized (payment pipeline) | Deals won (sales pipeline) | Deals open (sales pipeline) |
9. **Scorecard ⓐ:** one line per area: `Area · RAG · ≤10-word reason`

The report ends after the scorecard. **There is no appendix, no sources list and no data-gaps section.**

### Writing rules

- Plain business language; no jargon, no filler, no repeating anything in another section
- One fact per bullet
- No paragraphs anywhere. Bullets and tables only
- No record IDs, full conversation logs, Jira dumps, or quotes longer than 8 words
- Target length: Part A about 120 words, the whole report about 450 words or fewer

## 6. Final check (before delivering, not printed)

1. Every fact traces to a HubSpot ID or Jira key you collected; anything untraceable is removed.
2. Every date is inside the window (or marked Carried over).
3. Numbers match the records; the payment and sales pipelines are never combined.
4. Every judgement is marked ⓐ.
5. Nothing comes from outside HubSpot or the Jira MC board.
6. **Length limits are met:** Part A fits on one screen, the bullet and word caps are respected, and the whole report is about 450 words or fewer. If it's over, cut the least significant items.

## 7. Rules

- Read-only: never create, update or delete HubSpot or Jira records.
- Never report events from outside the window.