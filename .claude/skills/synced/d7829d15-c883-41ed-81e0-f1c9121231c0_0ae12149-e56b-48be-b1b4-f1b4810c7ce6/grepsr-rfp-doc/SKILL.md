---
name: "grepsr-rfp-doc"
description: "Turn a prospect's RFP, requirements doc or notes into a standard Grepsr proposal (Word + A4 artifact): plan headings first, ask for pricing/SLA, then draft with Grepsr boilerplate."
---

# grepsr-rfp-doc

Builds a standard, client-ready Grepsr proposal (about 6–8 pages) from whatever the prospect sent: a formal RFP, a requirements doc, an email or call notes. Roughly 70% is fixed Grepsr content (below) and 30% is tailored from the input. Depth scales with the input: a short requirement note gets the core sections only; a formal RFP may add sections the RFP asks for.

## Non-negotiables

- **Plan first, always.** Before drafting, present an initial plan: a short deal summary, the full list of headings the document will contain (standard sections plus any extra sections the input needs), and the questions below. Do not draft until the user confirms the plan.
- **Never invent numbers.** Pricing is always asked for. SLA targets are asked for; use the defaults in section 8 only if the user has none. Anything still unknown becomes a yellow `[placeholder]` and is listed on the internal notes page.
- **Versioning.** Every file is saved as `_v1`, `_v2`, ... Every edit (chat request or artifact comment) produces the next version; earlier versions are never overwritten.
- **Client-facing language only.** No internal phrases ("supplied materials", "confirm with team", "per the workbook"). Internal caveats go on the internal notes page.
- Never name competitors (Zyte, Apify, Tendem, Datahut). Never name Pline; say "in-house web scraping API".
- Do not include a references section, a tooling section, a contract-terms section, a liability clause or a Next Steps section.

## Step 1. Read the input

Extract: client name and contact, what they do, the data they need (sources/sites, data points, collection types), volumes, frequency, delivery method and format (S3, API, FTP, email, file type, schema), deadlines or schedules, quality expectations, security asks, commercial asks (pricing model, terms), target go-live date, and any attachments referenced but missing. Note inconsistencies (e.g., conflicting dates) to raise with the user.

## Step 2. Initial plan (wait for confirmation)

Send:

1. **Deal summary** (5–8 bullets): client, scope, volume, delivery, target date, hard spots (tight windows, difficult sources).
2. **Proposed headings**: sections 1–9 below, plus any additional sections the input requires (for example a requirement-by-requirement response, data schema, sample output, pilot scope), each with one line on what it will contain.
3. **Questions** (ask all at once):
   - Pricing: model (per million records, per run, fixed monthly, other), rates, minimum commitment / volume discount, one-time fees (initiation, new feed), minimum billing.
   - SLA: any targets to commit to? If none, the defaults in section 8 are used.
   - Target go-live date (if not in the input).
   - Outputs: Word file + A4 artifact by default; Google Doc upload on request.

Proceed only after the user confirms or edits the plan.

## Step 3. Document structure

Cover page: "GREPSR" label, title "Proposal: <short scope name>", line "Response to <Client> <RFP/requirements> dated <date>", Prepared for / Prepared by / Date / Contact (sales@grepsr.com | +1 (332) 205-9124 | grepsr.com), confidentiality line, and "Grepsr is a trading name of Tetra Data FZ-LLC, Ground Floor, DMC5, Dubai Media City, Dubai, UAE." Add a contents page only if the document runs over 6 pages.

Word file only: page 2 is "Internal Drafting Notes (remove before sending)", a table of open placeholders with section and owner.

### 1. Executive Summary (tailored)
- One paragraph restating the client's need in their terms; one paragraph on Grepsr's approach as a fully managed service.
- **Our Understanding of the Use Case**: a short paragraph plus one scope table (collection type or source, data points, frequency, volume if given). Add a volume-share table only if volumes are given.
- **Why Grepsr**: these 4 fixed bullets plus 1 tailored to the client's main concern:
  - 14+ years of managed web data extraction.
  - Built to the client's spec: their schema, file naming and delivery method, with no changes on their side.
  - Records are checked before they ship; only records that pass QA are delivered as successes.
  - Certified security: ISO/IEC 27001:2022 and SOC 2 Type II; client inputs are kept confidential.

### 2. Company Profile (fixed)
Overview table: Founded 2012 | Headquarters Dubai, UAE (Tetra Data FZ-LLC, Dubai Media City) | Teams: sales in the UAE, USA and Nepal; engineering and delivery in Nepal | 90+ employees | 1,500+ enterprise customers across North America, Europe, APAC, the Middle East and Australia | 10B+ records per month | 99.5% data accuracy | 24/7 support | Certifications ISO/IEC 27001:2022, SOC 2 Type II, GDPR compliant | Hosting AWS, US East (Ohio), us-east-2 | Products: managed data service; in-house, AI-powered web scraping API. No references section.

### 3. Technical Approach and Workflow (fully use-case dependent)
Nothing here is fixed. Derive the workflow steps from the input (intake, collection, caching, extraction, QA, retries, error handling, delivery, re-runs, monitoring, and any extra steps the requirement needs). Write one numbered step per stage, using the client's own terms (their delivery method, file names, schedules, rounds). Close with a workflow diagram drawn as vector SVG (see Build). Add subsections only where the input demands them (schedules and deadlines, schema/passthrough, onboarding new sources, infrastructure). Standard positions to reuse when relevant:
- Input files validated by name and run date on every run; the latest valid input is processed.
- One standard schema across sources; no schema change unless the client requests or agrees.
- Every field the source page shows is collected.
- Laddered retries in the Grepsr SDK: when one access method fails, the next uses a more advanced one (higher-grade proxy, unblocker, JavaScript rendering) until the page is collected or the retry limit is reached. Errors are emitted only after retries are used up.
- Raw page source cached for 30 days; corrected data re-parsed from cache and re-delivered without re-fetching.

### 4. Compliance (generic, extended only by the input)
Generic text: Grepsr is certified to ISO/IEC 27001:2022 and holds a SOC 2 Type II report (independently audited controls); data handling is GDPR-aligned. The SOC 2 report and ISO certificate are shared once a mutual NDA is signed. Add a requirement-by-requirement compliance table (Requirement | Status: Meets / Meets (alt.) | Notes) only when the input lists explicit requirements. No Firm/Flex column.

### 5. Quality Assurance (fixed, tailored lightly)
- QA infographic, 3x3 grid (title cell + 8 checks), each check with "Catches" and "If it fails". Default checks: block/captcha detection; redirect validation; schema validation; required-field completeness; format and value checks (outliers, duplicates); count reconciliation; template drift / day-over-day trend monitoring; human sampling against the live page. Swap in input-specific checks where they fit better.
- One paragraph: QA rules run automatically in the Grepsr platform (formats, must-have values, schema, day-over-day trends); QA reviewers check randomized samples on every batch (AI-assisted and human); extraction trends and QA metrics are visible in the platform; monthly review with the account manager; the account manager reaches out proactively on any issue to update the client and agree a solution.
- Alerts by email or webhook, plus a shared Slack channel for instant updates and coordination.

### 6. Security and Data Handling (fixed)
Certifications (above) | Hosting AWS us-east-2 | Least-privilege access to client systems | Client inputs confidential: never shared, resold or used for other customers | AI tools may help engineers write crawlers and run QA; client data is not processed by them | Page cache kept 30 days, then deleted per contract; client data deleted or returned at termination | Data ownership: the client owns its inputs and all deliverables (work-for-hire); Grepsr does not claim ownership of the output data, as it is publicly available data.

### 7. Implementation Plan (fixed template)
Vertical-timeline infographic with 5 phases, each with timing, activities and exit criteria: Kickoff and scoping (week 0–1) → Build (weeks 1–2) → Sample / POC run (weeks 2–4, client reviews samples) → Go-live (production delivery to the client's naming and delivery standard) → Hypercare (first 30 days). Use relative weeks; add calendar dates only if a target date is known. End with a dependency band (access, inputs and sample feedback needed on time).

### 8. Service Levels and Support
Use the user's SLA targets if given. Otherwise defaults: field accuracy 99.5%; minor template or selector changes fixed the same business day; major changes 2–3 business days with impact and mitigation shared; significant anti-bot changes assessed per change. One "Target" column only.
- **Service credits:** "Grepsr stands behind every delivery. If any data is incomplete or inaccurate because of Grepsr's negligence, the client is credited for it, so they only pay for data that meets the agreed standard."
- **Support model:** Points of contact: Joe Grey, US Sales Lead, based in Ohio, US, or the client's dedicated account manager (agreed at kickoff); either is the main contact for any queries. 24/7 coverage: Joe covers US working hours and the account manager covers the rest, so the client can always reach a named point of contact. Do not name Nepal here. Technical lead: Nikesh Shrestha, Data Operations Manager. Escalation: Joe Grey / CSM → Binodit Shrestha (Principal Sales Consultant) → Pravin Rampaul (VP of Sales & Tech).

### 9. Pricing (always from the user)
Build the table from the user's pricing (e.g., Collection type | Avg daily records | Monthly records | Price per million | Monthly total, with a total row). Add fee lines (initiation fee, new-feed setup fee, minimum billing for new feeds, minimum monthly commitment / volume discount) only when the user provides them. State currency and that taxes are excluded. If the client asked for a different pricing structure, flag the difference in the internal notes.

### Additional sections
Add only those agreed in the Step 2 plan (e.g., response to specific RFP questions, schema/sample output, pilot scope).

## Step 4. Build

- **Brand:** Indigo #2A1E5C (headings, table headers), Blue #1276FF (subheadings, accents), no gradients. Word body font Arial; artifact headings Space Grotesk, body Inter.
- **Word file:** build with a docx-js script (load the docx skill), US Letter or A4 as asked, tables with header shading in Indigo and zebra rows, yellow-highlighted bold `[placeholders]`, figures as PNG with captions ("Figure N. ..."). Validate, then save as `Grepsr-Proposal-<Client>_vN.docx`.
- **A4 artifact:** convert the Word content to HTML and paginate it into A4 sheets (794 x 1123 px, 56/68 px padding, header "GREPSR | Proposal for <Client>", footer "Confidential | Page X of Y"). Paginate with a script that flows blocks into sheets, splits tables over 8 rows and long lists across pages with repeated table headers, keeps headings with the next block, and builds the contents page from where each H1 lands. Embed figures as inline SVG. Scale sheets to fit narrow screens. Republish to the same file path on every version.
- **Diagrams and infographics:** load the infographics-grepsr skill for tokens and pipeline (Manrope, 7 px strokes, SVG + outlined SVG + PDF + PNG). Draw every diagram as vector, never a pasted screenshot. Size for A4 portrait print: about 2400 px wide canvas, names around 58 px, body text at least 46 px, so printed text is about 9 pt or larger. Workflow diagram: left-to-right stages with client / Grepsr / client ownership pills, decision diamonds for QA, retries and re-runs, and a monitoring band.
- **Google Doc:** on request, upload the .docx to Drive as a Google Doc and remind the user the contents page needs a refresh there.

## Step 5. Check before delivering

- Every number traces to the input or the user; no invented figures.
- Placeholders are listed on the internal notes page.
- No internal language, competitors, Pline, references, tooling, contract-terms, liability or Next Steps sections.
- Render the artifact and check no page overflows and figures are legible at A4.

## Revisions

Apply each change to the build script, produce the next `_vN`, republish the artifact, and for artifact comments reply in the comment's thread with what changed and the new file name. Update matching text elsewhere in the document (e.g., the same term in another section) and say so in the reply.