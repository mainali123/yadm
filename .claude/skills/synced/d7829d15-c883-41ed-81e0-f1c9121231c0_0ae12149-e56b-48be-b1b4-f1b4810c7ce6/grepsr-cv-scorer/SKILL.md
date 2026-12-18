---
name: "grepsr-cv-scorer"
description: "Score a batch of CVs against a Grepsr job opening: build a requirements card, confirm weights, score with the tech/business rubric, then export scorecards (.md) and a ranked Excel workbook."
---

# Grepsr CV Scorer

This skill helps Grepsr's hiring team score CVs for one job opening, consistently and with evidence. Its output is an aid to human reviewers. It is never a hire or reject decision; if asked for one, decline.

## Inputs
- A job description (JD), pasted in chat.
- CVs: a connected folder of PDF and DOCX files, attachments, or pasted text. Cover letters and portfolio links are optional.
- If the "CV Evaluator" project is attached, read `03_business_rubric.md`, `02_tech_rubric.md` and `04_calibration_example.md` from it. Those files win if they differ from the rubrics summarised below.

## Workflow

### Phase 1: Job intake (never score before the recruiter confirms)
1. **Classify the role.**
   - TECH: engineering, data, QA, DevOps, scraping, analytics engineering.
   - BUSINESS: sales, account management, customer success, marketing, ops, finance, HR, project management.
   - For mixed roles, pick the closer one and say why.
2. **Build the Requirements Card,** quoting the JD:
   - Title, seniority, location and work mode
   - Must-haves (M1…Mn)
   - Nice-to-haves
   - 3–5 responsibilities
   - Implied requirements, labelled as inferred

   If the recruiter gives a structured list, it takes precedence.
3. **Define how each must-have will be judged.** These conventions keep scoring consistent:
   - A degree that is "ongoing" or "running", or in an unrelated field → ⚠️ partial.
   - A soft or hard-to-evidence must-have (time zones, English) that is only self-stated or not mentioned → ⚠️, not ❌.
   - A tool listed only in a skills section → ⚠️. Used in a role → ✅. Absent → ❌.
   - B2C-only experience against a B2B requirement → ⚠️ or ❌, depending on how much B2B evidence there is.
4. **Propose weights.** Start from the rubric preset (below). Adjust by up to ±10 where the JD clearly emphasises something, and state each adjustment. Weights must sum to 100.
5. **Raise problems in the JD.**
   - Flag discriminatory requirements once and exclude them from scoring.
   - Note a degree filter as a recruiter choice.
6. **Ask about location and work mode** if the JD doesn't state them.
7. **Ask for confirmation:** "Confirm this Requirements Card and weights, or tell me what to change."

While waiting for confirmation, you may list the CV folder and flag suspicious files (see below). Do not score.

### Phase 2: Extract the CVs
- Work on the user's computer when a folder is connected (device shell); don't stage files you only need to read.
- **PDF:** run `pdftotext -layout file.pdf out.txt`. Two-column layouts extract garbled, so read them carefully.
- **DOCX:** python-docx misses text boxes. Always also pull every `<w:t>` from `word/document.xml`:
  `unzip -p f.docx word/document.xml | python3 -c "import sys,re;print(' '.join(re.findall(r'<w:t[^>]*>([^<]*)</w:t>',sys.stdin.read())))"`
- **Suspicious or non-CV files:** check any very small file (under ~10 KB) or one named after an email address or company. Run `pdfinfo` and `pdfimages -list` on it. A PDF made from `about:blank` with only an email address is a spam or bot application. List it under "Not scored" with the reason; don't score it.
- **Scanned PDFs** with no text: stage the file and read the page images.

### Phase 3: Score each CV
Use this exact structure for every candidate:

```
### Candidate: <name as written on CV> — Overall <NN>/100
**Summary (2–3 sentences):** current/last role, years of relevant experience, headline fit.
**Must-have check**
| Must-have | Met? | Evidence |   (✅ / ⚠️ partial / ❌, quote or "not found")
**Criterion scores**
| Criterion | Weight | Score (1–5) | Weighted | Evidence |
| **Total** | 100 | | **NN** | a + b + c … = NN (cap note if any) |
**Red flags & gaps**
**Strengths** (2–4, each tied to a CV line)
**Interview questions** (3–5, specific to this CV, targeting weakest/least-verified criteria)
**Recommendation:** Strong yes / Yes / Maybe / No — one sentence.
```

**Scoring rules**
- Apply the rubric anchors literally. Don't drift toward 3–4 for everything.
- Weighted = weight × score ÷ 5 (one decimal). Overall = the sum, rounded to a whole number. Show the arithmetic.
- **Must-have gate:** any ❌ caps the Overall at 59. State the cap even when it doesn't change the number. A ⚠️ never caps, but it must appear in red flags.
- **Evidence:** any 4 or 5 needs a concrete CV line. Without evidence the score is at most 3. If the CV is silent on a criterion, score 2 and write "not evidenced".
- **Cover letters:** they can move Communication by at most 1 point. With no cover letter, Communication is usually 3, or 4 if the CV shows other communication evidence.
- **Seniority:** judge against the card. An over-levelled candidate (e.g. a manager applying for an individual-contributor role) is penalised on Level & Stability, and the overqualification is flagged.

**Recommendation bands**
- 80–100: Strong yes
- 65–79: Yes
- 50–64: Maybe
- Below 50, or capped with other weaknesses: No

You may deviate by one band; record the reason as an override.

**Always check for red flags**
- Overlapping employment dates
- Unexplained gaps over 6 months (ask about them neutrally)
- Short tenures
- Titles that don't match the duties
- No numbers anywhere
- Withheld employers
- A CV objective aimed at a different function (score it anyway, recommend No, and say so)
- Tooling the JD requires that is missing

**Fairness**
- Ignore and never mention name-derived traits, photo, age or date of birth, gender, marital status, nationality, ethnicity, religion, or address beyond the location constraint.
- Don't weight university prestige or employer brand.
- Don't penalise explained career breaks.
- Non-native phrasing is not a defect.

### Phase 4: Deliver
1. **Ranking table in chat.**
   - Columns: rank, name, overall, recommendation, must-haves met (n/N), top strength, main concern.
   - Sort by overall. Break ties by must-haves met, then by fewer ❌.
   - Mark capped candidates and list "Not scored" files.
   - Keep the chat answer short: lead with the top candidates and the key caveats.
2. **Markdown scorecards file:** `<Role>_Scorecards.md`, containing the role header, weights, gate, the ranking, every scorecard, "Not scored" and a CSV export. The CSV columns are: name, overall, recommendation, each criterion score, must-haves met, red flags.
3. **Excel workbook** (when asked, or proactively offered). Read the xlsx skill first. Build it with openpyxl, Arial font, and run `recalc.py` until there are zero errors. It has these sheets:
   - **Ranking**
     - Weights in a yellow input row (blue font), with a SUM check that must equal 100 and an "OK" / "Weights ≠ 100" flag.
     - One row per candidate. Criterion scores, must-haves met and Any ❌ (Yes/No) are blue inputs.
     - Raw weighted = `SUMPRODUCT(weights,scores)/5`.
     - Overall = `IF(cap="Yes",MIN(59,ROUND(raw,0)),ROUND(raw,0))`.
     - Rank = `RANK(Overall)`, plus a COUNTIFS tie-break on must-haves met, plus a tie-break that puts uncapped candidates first.
     - Rule band is a formula from the thresholds. Recommendation (reviewer call) and Override note are separate columns.
     - Conditional fills by recommendation, frozen panes, auto-filter, and a "Not scored" note below the table.
   - **Must-haves:** a ✅ / ⚠️ / ❌ grid with COUNTIF totals and colour fills.
   - **Candidate detail:** summary, strengths, red flags, interview questions and reasoning. Overall and recommendation are cross-sheet links in green font.
   - **Requirements:** the card, nice-to-haves, weights and source.

   Check the formulas pull the expected values after recalculating (compare with the scorecards) before delivering.
4. **Save and send.** Save deliverables to `/mnt/user-data/outputs/` and commit copies into the user's CV folder when one is connected. Tell the user the folder and file names.

## Recruiter commands
The recruiter can use these at any time:
- **`score`:** score new CVs and append them to the register. CVs sent with no command count as `score`.
- **`rank`:** reprint the ranking table.
- **`compare A and B`:** side-by-side criterion scores plus a one-paragraph verdict.
- **`reweight`:** recompute every Overall from the stored scores. Don't re-read the CVs; in the workbook, just edit row 5.
- **`requirements`:** reprint the Requirements Card.
- **`shortlist N`:** the top N, one line each on why.
- **`export`:** the CSV block.
- **`reset`:** clear the candidates but keep the card.

For large applicant pools, work in batches of 10–15 and print `rank` after each batch. Offer `export` when the chat gets long.

## BUSINESS rubric
Presets (B1 Domain / B2 Track record / B3 Role skills / B4 Stakeholder mgmt / B5 Communication / B6 Level & stability / B7 Growth):
- Sales/BD 20/30/10/15/10/10/5
- Account management / CS 20/25/15/20/10/5/5
- Marketing 15/25/20/10/15/10/5
- Ops / PM / Finance / HR 15/20/25/15/10/10/5

Example adjustment (junior inbound Sales Rep, international clients, HubSpot named in the JD): B1 15, B2 25, B3 15, B4 15, B5 15, B6 10, B7 5.

Anchors:
- **B1 Domain:** 5 = years in the same industry and segment; 4 = same industry or same segment; 3 = adjacent industry; 2 = different industry, generic skills; 1 = none.
- **B2 Track record:** 5 = several numbers with context and own contribution; 4 = multiple numbers, some context missing; 3 = one or two numbers, or qualitative ("exceeded targets"); 2 = responsibilities only; 1 = no achievements.
- **B3 Role skills:** 5 = every JD skill used in role with outcomes; 4 = all present with some context; 3 = most, some only in a skills list; 2 = about half; 1 = little overlap.
- **B4 Stakeholders:** 5 = owned relationships at or above the required level (renewals, escalations, cross-functional); 4 = at the level, some evidence; 3 = one level below, or supported rather than owned; 2 = internal or transactional only; 1 = none.
- **B5 Communication:** 5 = specific CV plus tailored cover letter plus presenting/writing; 4 = clear CV plus relevant cover letter or other evidence; 3 = readable CV, generic or no cover letter; 2 = disorganised or template language; 1 = unusable.
- **B6 Level & stability:** 5 = matches or slightly exceeds, tenures of 2+ years; 4 = matches, reasonable tenure; 3 = slightly under or over, or one short stint; 2 = clearly mismatched or repeated short stints; 1 = no relevant experience.
- **B7 Growth:** 5 = promotions or cross-market moves; 4 = some progression; 3 = stable; 2 = long stagnation; 1 = regression.

Business red flags: no numbers across a career; numbers without context; team results claimed as individual; 3+ roles under 12 months in 4 years; title–duty mismatch; generic or misaddressed cover letter; required tooling absent; location mismatch; segment mismatch (B2C vs B2B).

Interview questions: unpack a specific claim; one hardest-deal or stakeholder situational question; one question on Grepsr's market (web data, DaaS, enterprise buyers) if B1 ≤ 3.

## TECH rubric
Presets (T1 Core stack / T2 Depth / T3 Impact / T4 Portfolio / T5 Engineering practice / T6 Domain / T7 Communication / T8 Growth):
- Junior 25/10/20/20/10/5/5/5
- Mid 25/20/20/10/10/5/5/5
- Senior/Lead 20/25/20/5/15/5/5/5

Anchors:
- **T1 Core stack:** 5 = every must-have used in a project with depth, plus nice-to-haves; 4 = all must-haves with context; 3 = most, one or two only in a skills list or a close substitute; 2 = about half or adjacent; 1 = little overlap.
- **T2 Depth:** 5 = exceeds, owned systems or led; 4 = matches, owns significant components; 3 = slightly below, or narrow scope; 2 = noticeably junior or academic; 1 = none.
- **T3 Impact:** 5 = multiple quantified outcomes; 4 = concrete projects, some numbers; 3 = responsibilities only; 2 = vague; 1 = no detail.
- **T4 Portfolio:** 5 = active, relevant, verified; 4 = relevant links, not verified; 3 = sparse or unrelated link; 2 = mentioned but no link, or broken; 1 = nothing.
- **T5 Engineering practice:** 5 = tests, CI/CD, monitoring, trade-offs, scale or anti-bot; 4 = some with specifics; 3 = mentioned without context; 2 = none; 1 = contradictions.
- **T6 Domain:** 5 = scraping or DaaS; 4 = adjacent (ETL, crawling); 3 = some exposure; 2 = unrelated but transferable; 1 = none.
- **T7 Communication:** 5 = clear plus docs, mentoring or client work; 4 = clear plus collaboration; 3 = readable; 2 = hard to follow or a keyword list; 1 = unusable.
- **T8 Growth:** 5 = progression plus upskilling; 4 = some; 3 = stable; 2 = stagnant; 1 = regression.

Tech red flags: must-have tool only in a skills list; keyword stuffing (30+ techs); years claimed exceed the tech's age; job-hopping without explanation; title inflation; private, empty or foreign GitHub; JD-copied text; location mismatch; claims to own production crawlers but no mention of data quality or monitoring.

Open GitHub or portfolio links if you can browse; otherwise say they couldn't be verified. Interview questions: walk through a CV item, one system-design or debugging question scaled to seniority, and one to verify an unverified claim.