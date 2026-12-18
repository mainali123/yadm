---
name: "grepsr-contract-review"
description: "Review an MSA, SoW, Order Form or combined MSA+SoW (Grepsr's own paper or client paper) from Grepsr's perspective, flag risks and suggest redlines."
---

# Grepsr Contract Review (MSA / SoW)

Use when Shiva asks to review, check, redline or compare an MSA, SoW, Order Form, vendor agreement, PO or combined MSA+SoW. The review is always from **Grepsr's (vendor's) perspective**. Grepsr is a managed web-data extraction (DaaS) company.

## 0. Context
- Grepsr contracts through two entities:
  - **Tetra Data FZ-LLC** (Dubai, DIFC law). This is the default since 2025.
  - **Grepsr Pvt. Ltd.** (Kathmandu; older contracts use Ohio law).
- Signatory: Amit Chaudhary, CEO. Shiva drafts the review comments and Amit approves or adds to them.
- Formats:
  - Standalone MSA. Usually has **no pricing clause**; pricing lives in the SoW or Order Form.
  - Standalone SoW (OTP or Recurring).
  - Both combined in one document.
- Reference documents in Google Drive:
  - Template folder "MSA AND NDA Templete" (154PcMtD3AgXAuZ8v8XIDxksVtbrDp0s3)
  - SOW folder (1p-zPnoT2bsFfIF2bQRal19QzPQA_np_u)
  - Signed contracts in "MSA Dump from Panda Doc" (1SeTCVx7OcurR1f5gcpO5EQ8CFng3FSDU)

## 1. Intake
1. Get the document. It may be attached, linked in Drive, or in a connected folder. Read the whole thing, including comments and tracked changes. For .docx redlines, parse the XML (w:ins / w:del / comments) to tell inserted text from deleted text.
2. Identify:
   - **Type**: MSA, SoW, Order Form, combined, or client paper such as a PO or vendor agreement.
   - **Whose paper**: Grepsr's template or the client's.
   - **Deal type**: OTP or recurring.
3. If a key fact can't be inferred, ask before reviewing. Key facts: which entity is signing, the deal value or term, and whether it's a one-time project or recurring.

## 2. Structural checks (always)
- **Entity consistency.** The vendor entity and address must match in the header, signature block and invoicing. This has been wrong before (McKinsey, Gap Intelligence).
- **Order of precedence.** If MSA and SoW are combined, or an SoW sits under an MSA, a precedence clause must exist: the SoW wins on scope and pricing, the MSA wins on legal terms. Flag it if missing.
- **Pricing hook.** If the MSA has no pricing, check that it points to fees in the SoW or Order Form and still sets payment terms, tax and late-payment rules.
- **Hygiene.** Section numbering and cross-references (especially the survival clause), duplicate sub-letters, placeholders (XXX, "X days", blank dates), typos ("Order From", "Vender", "EXIHIBIT"), numbers that don't match their words ("thirty (14)"), template payment alternatives left in, dates in the future, wrong customer name in the file.

## 3. Clause checklist with Grepsr positions
For each clause, record the current position, a risk rating (High/Med/Low), Grepsr's ideal position, the fallback, and suggested wording.

| # | Clause | Red flags | Grepsr ideal | Fallback |
|---|---|---|---|---|
| 1 | Limitation of liability | Vendor-only uncapped carve-outs; a liability *floor*; indemnity outside the cap | Mutual cap at fees paid in the prior 12 months, applying to indemnity; no indirect damages or lost profits | Super-cap of 2–3x fees for confidentiality or data breach only |
| 2 | Indemnity | One-way; covers "any performance/Deliverables"; IP or platform-operator claims | **Mutual.** Customer indemnifies for its use of the Deliverables, its selected sources and its instructions. Grepsr's indemnity is limited to gross negligence, wilful misconduct or breach of law, with knowledge qualifiers | Mutual with a carve-out for client-chosen sources and instructions (the CommerceIQ outcome) |
| 3 | Source legality / ToS | Vendor warrants scraping is lawful or non-infringing | Customer confirms its sources and use are lawful. Grepsr respects robots.txt and isn't liable for following instructions | Carve-out for Customer-identified sources |
| 4 | Warranties | "Deliverables are accurate"; non-infringement of third-party content; "complies with all laws" | Deliverables reasonably reflect the source at the time of extraction; commercially reasonable methods; no warranty on rights in third-party content | "Materially comply" plus knowledge qualifier |
| 5 | IP / ownership | Deliverables defined broadly enough to sweep in crawlers, code or tooling; IP warranty on public data | No ownership claim on public data. Grepsr keeps its pre-existing IP, crawlers, code, methods and know-how. Work-for-hire is acceptable for the Deliverables only | Licence to anything embedded in the Deliverables |
| 6 | Acceptance / issue window | 60–90 day windows; no deemed acceptance | **30 days maximum** ("The maximum duration that we can agree is 30 days"), then deemed accepted. Remedy is re-delivery or fix | Refund limited to undelivered or rejected portions, after 2 failed re-deliveries |
| 7 | Termination for convenience | Customer exits "without liability"; "no obligations" after termination | Customer pays fees accrued to the termination date. Setup fees non-refundable. Minimum term. Waived setup fees repaid on early exit | 30 days' notice, but only after the first term |
| 8 | Payment | Net 45–60+; milestone payments only on acceptance; liquidated damages on Grepsr; no late fee | Net 7–30; 1.5–2% monthly late interest; suspension after 15 days overdue; payments without withholding (gross-up); setup fee upfront | Tranches (e.g. 25/35/40) with the first tranche before work starts; Net 15 |
| 9 | Confidentiality | All Deliverables, including public data, treated as the Customer's confidential info; 5-day return or destroy; 10-day prior notice for compelled disclosure | Customer's confidential info covers its compilation and requirements, not the public data; Grepsr may collect the same sources for others; 7–30 day destruction with backups excluded; notice "where legally permitted" | 7-day window "subject to unforeseen circumstances and system issues" |
| 10 | Data retention / PII / DPA | Retention or deletion obligations for data Grepsr doesn't store; broad DPA | State that no personal data is processed unless the SoW says otherwise. Any DPA is separate and limited in scope | Short deletion window plus provenance logs |
| 11 | SLA / remedies | 24/7 coverage; liquidated damages (e.g. 2% per week); service credits with no cap | Response-time commitments only (acknowledge in 8h, minor fix in 24h, major fix in 3–5 business days), timed from when the issue is reported, in Nepal business hours | Severity matrix: ≤2h in business hours, ≤5h off-hours, best-efforts restore in 24h |
| 12 | Force majeure | Vendor not covered, or no mention of source changes | Include site changes, blocking, captchas, anti-bot measures and third-party platform outages | — |
| 13 | Specs / scope | Fields, formats or quality the source can't provide (e.g. dialect, accent, bit depth) | Remove or reword to "subject to availability" or "native format" ("We won't be able to…") | Best efforts plus a change request |
| 14 | Change requests | Unlimited free changes | Change orders with assessed cost; volume is a cap, not a commitment; "target volumes may vary" | A fixed number of free changes (e.g. 3–6) |
| 15 | Price / renewal | Fixed price for life; no review | Fixed pricing only for identical scope; annual review with 30 days' notice (in the SoW, not the MSA) | Renewal increase capped (e.g. 1.2x) |
| 16 | Governing law / venue | Customer's jurisdiction | DIFC (Tetra Data) | Customer's law is usually acceptable (Colorado, Washington, Delaware) if the cap and indemnity are fixed |
| 17 | Assignment / change of control | Consent needed for any assignment; customer can terminate on change of control | Assignment to affiliates or a successor allowed without consent | Accept customer's change-of-control right |
| 18 | Restrictive covenants | Exclusivity; non-compete; AI-model or data exclusivity; non-solicit on Grepsr only | None, or mutual non-solicit | Exclusivity limited to the Customer's specific deliverable, and priced in |
| 19 | Promotion | — | Logo use with consent (standard) | Accept removal |

Usually accept without pushback: customer's governing law, termination for convenience (with the payment protections in #7), confidentiality and no-use clauses, ToS version lock, non-exclusive engagement.

## 4. SoW-specific checks
- Scope: sources, fields (or a linked sheet), frequency, delivery method and format actually selected (not a blank checklist).
- Volume: records per period, a definition of "record", the overage rate, and cap vs commitment.
- Fees: setup, extraction or subscription, per-unit pricing. If setup is waived, check there is a clawback on early exit.
- Payment: one option chosen with days filled in; no leftover alternatives; taxes and bank charges on the Customer.
- Assumptions: no login, 2FA, CAPTCHA or anti-bot; regional IPs; customer supplies URLs and schema.
- Out of scope: post-processing, normalisation, images, NLP. Make sure exclusions don't contradict AI or other added scope.
- Term: one-time project ends at final delivery with no auto-renew; recurring has a minimum term and renewal.
- Acceptance (30 days), issue-response SLA, third-party source dependency clause, change management.
- Quote validity date, Terms of Service clause and signature block present.

## 5. Output format
1. **Header:** document, type, whose paper, entity and law, deal type, and assumptions made.
2. **Verdict:** sign as is / sign with minor fixes / needs negotiation / escalate to Amit. Give 3–5 bullets on the biggest risks.
3. **Risk table:** Clause | Current text (short quote) | Risk H/M/L | Issue | Proposed redline (exact wording) | Fallback.
4. **Missing clauses** to add.
5. **Hygiene fixes** list.
6. **Comment-ready lines:** short margin comments in Shiva's style (direct, e.g. "Indemnification has to be mutual from both end.", "We can agree to a 7 days window…").
7. **Questions for Amit** for decisions above Shiva's authority: uncapped exposure, liquidated damages, exclusivity, unusual law.

If asked for a redlined file, produce a .docx with tracked changes and comments (use the docx skill), saved next to the source file in the connected folder. Otherwise present the review in chat as tables.

## 6. Rules
- Bullet-first and concise. Use tables for clause findings.
- Quote the exact clause text being flagged. Never paraphrase a risk without citing the clause.
- Flag assumptions explicitly. Don't invent deal numbers.
- End with a short note that this is not legal advice and that final wording should be checked with counsel or Amit.