---
name: "grepsr-rfp-deck"
description: "Turn a prospect's RFP, requirements doc or notes into an editable Grepsr proposal deck (Claude Slides artifact, Grepsr design system): plan slides first, ask for pricing/SLA, then build."
---

# grepsr-rfp-deck

Presentation twin of `grepsr-rfp-doc`. Same content rules and boilerplate, delivered as an editable **Claude Slides artifact** (16:9, 1920x1080) in the Grepsr design system, about 10-12 slides. Roughly 70% fixed Grepsr content, 30% tailored from the input. A short requirement note gets the core slides only; a formal RFP may add slides the RFP asks for.

## Non-negotiables

- **Plan first, always.** Present the deal summary, the slide list and the questions (Step 2). Do not build until the user confirms.
- **Never invent numbers.** Pricing is always asked for. SLA targets are asked for; use the defaults in slide 10 only if the user has none. Anything still unknown is listed in chat and in the slide's speaker notes, not shown on the slide, unless the user asks for visible placeholders.
- **Versioning.** Every publish carries a `label` of `vN` (v1, v2, ...). Every edit (chat request or artifact comment) is the next version; never overwrite a version the user has not seen. Re-read a slide before editing it: the user also edits in the deck editor.
- **Client-facing language only.** No internal phrases ("supplied materials", "confirm with team", "per the workbook"). Internal caveats go in chat or speaker notes.
- Never name competitors (Zyte, Apify, Tendem, Datahut). Never name Pline; say "in-house web scraping API". Only exception: the 2024 and 2026 milestones on the fixed Company Overview slide (slide 2), which keep their wording.
- No tooling, contract-terms, liability or Next Steps slide. A references slide only if the RFP requires references and the user confirms the names (see Additional slides).

## Step 1. Read the input

Extract: client name and contact, what they do, data needed (sources, data points, collection types), volumes, frequency, delivery method and format (S3, API, FTP, email, file type, schema), deadlines or schedules, quality expectations, security asks, commercial asks (pricing model, terms), target go-live date, mandatory response items and evaluation criteria, and any attachments referenced but missing. Note inconsistencies to raise with the user.

## Step 2. Initial plan (wait for confirmation)

Send:

1. **Deal summary** (5-8 bullets): client, scope, volume, delivery, target date, hard spots.
2. **Proposed slides**: the standard slides below plus any extra slides the input needs, one line each on content.
3. **Questions** (all at once):
   - Pricing: model (per million records, per run, fixed monthly, other), rates, minimum commitment / volume discount, one-time fees (initiation, new feed), minimum billing. If the RFP asks for a different structure (e.g. price per feed with volume bands), say so and ask how to respond.
   - SLA: targets to commit to? If none, the slide 10 defaults are used.
   - Target go-live date (if not in the input).
   - References: only if the RFP requires them. Which customers, and can they be named?
   - Deliverable: Slides artifact by default; PDF/PPTX are downloads from the deck.

## Step 3. Slide structure

Every content slide: live `<h2>` heading at the top-left margin in the same style on every slide (never a title baked into an image), and the footer row `Proposal | <year> | Copyright © Grepsr` (left) plus page number (right) at `bottom:64px`. No eyebrow/kicker labels above headings. Text is at least 24px.

1. **Cover** (hero mode): "Prepared for" + client name, title "Proposal: <short scope name>", one-line need statement, date, Prepared by Grepsr, Grepsr logo bottom-right.
2. **Company Overview** (fixed; copy the template under "Slide 2 template" below as it is): heading "Company Overview"; left column: "Strategic locations for global coverage of time zones.", world map with Grepsr locations (USA, Dubai, Nepal), 5 stat tiles (10B+ Records / month, 1,500+ Enterprises, 99.5% Data accuracy, 14+ yrs In business, 24/7 Support); right column: "Grepsr Milestone" timeline 2012 / 2017 / 2020 / 2024 / 2026. Change nothing except the footer year and page number.
3. **Executive summary** (tailored): the client's need in their terms; Grepsr's approach as a fully managed service; **Why Grepsr** as 4 fixed points plus 1 tailored to the client's main concern:
   - 14+ years of managed web data extraction.
   - Built to the client's spec: their schema, file naming and delivery method, no changes on their side.
   - Records are checked before they ship; only records that pass QA are delivered as successes.
   - Certified security: ISO/IEC 27001:2022 and SOC 2 Type II; client inputs kept confidential.
4. **Our understanding / scope**: stat tiles for the headline volumes (only if given) and a scope table (collection type or source, data points, frequency, volume). Merge into slide 3 for short inputs.
5. **Technical approach and workflow** (fully use-case dependent): workflow infographic derived from the input (intake, collection, caching, extraction, QA, retries, error handling, delivery, re-runs), in the client's terms (their delivery method, file names, schedules, rounds). Standard positions when relevant: input files validated by name and run date, latest valid input processed; one standard schema, no schema change unless the client agrees; every field the source page shows is collected; laddered retries (higher-grade proxy, unblocker, JS rendering) until collected or the limit is reached, errors emitted only after retries are used up; raw page source cached 30 days, corrections re-parsed from cache and re-delivered without re-fetching. Add an **Infrastructure** or **Schedules/Schema** slide only if the input demands it.
6. **Compliance**: Grepsr is certified to ISO/IEC 27001:2022 and holds a SOC 2 Type II report; GDPR-aligned handling; SOC 2 report and ISO certificate shared once a mutual NDA is signed. Add a requirement table (Requirement | Status: Meets / Meets (alt.) | Notes) only when the input lists explicit requirements; otherwise merge into slide 8.
7. **Quality assurance**: a dark panel with the 99.5% accuracy figure and 4 short items (anomaly detection, quality scores and alerts, human review of randomized samples, site-change adaptation), plus 8 check cards. Default checks: block/captcha detection; redirect validation; schema validation; required-field completeness; format and value checks (outliers, duplicates); count reconciliation; template drift / day-over-day trends; human sampling against the live page. Swap in input-specific checks where they fit. Optional recognition band: Capterra and G2 ratings fetched live, plus award badges from grepsr.com. Alerts by email or webhook plus a shared Slack channel.
8. **Security and data handling** (fixed): three dark badge boxes (ISO 27001:2022, SOC 2 Type II, GDPR) with the badge images, then cards: least-privilege access; client inputs confidential, never shared, resold or used for other customers; AI tools may help engineers write crawlers and run QA, client data is not processed by them; page cache kept 30 days, then deleted per contract; client data deleted or returned at termination; the client owns its inputs and all deliverables (work-for-hire).
9. **Implementation plan**: process-strip infographic, 5 phases with timing and exit criteria: Kickoff and scoping (week 0-1) -> Build (weeks 1-2) -> Sample / POC run (weeks 2-4, client reviews samples) -> Go-live -> Hypercare (first 30 days). Relative weeks unless a target date is known. Dependency line: access, inputs and sample feedback needed on time.
10. **Service levels and support**: user's SLA targets if given, else defaults: field accuracy 99.5%; minor template or selector changes same business day; major changes 2-3 business days, assessed per change, impact and mitigation shared; significant anti-bot changes assessed per change. Service credits: "Grepsr stands behind every delivery. If any data is incomplete or inaccurate because of Grepsr's negligence, the client is credited for it." Grepsr Platform card: dashboards, delivery monitoring, QA reports. New-source onboarding: send details to your CSM -> feasibility -> confirmation -> production rollout. Escalation chain (cards joined by `x-shape kind="arrow-right"`): Joe Grey (US Sales Lead, Ohio) or dedicated account manager (agreed at kickoff) -> Binodit Shrestha (Principal Sales Consultant) -> Pravin Rampaul (VP of Sales & Tech). Technical lead: Nikesh Shrestha, Data Operations Manager. Note: Joe covers US working hours and the account manager covers the rest. Do not name Nepal here.
11. **Pricing** (always from the user): headline tiles (monthly total, one-time fees) and a table (e.g. Collection type | Avg daily records | Monthly records | Price per million | Monthly total, with a total row). Fee lines only when given. Notes: currency, taxes excluded, volume discount / minimum commitment if given.
12. **Closing** (hero mode, fixed): "Unleash the power of quality data", "Get started by sending us your project details", sales@grepsr.com, +1 (332) 205-9124, www.grepsr.com, Grepsr logo.

### Slide 2 template

Write `project/slides/about.html` exactly as below. Layout, text, colors and sizes are fixed; only `<year>` and the page number change. Fonts follow the Manrope-only rule.

**Map image:** copy asset `8f1ed5e5f3a23a80b66cebd68a87c0a7` from the source deck https://claude.ai/artifact/Hu4XNK1HYLwzQaaWpK5hVs (Artifact `copy_asset` / `asset:true` with `from_url` and `asset_ids`) and put the returned URL in `src` in place of `<MAP_URL>`. If the copy is refused, ask the user for the map file and upload it; never leave a broken `src`.

```html
<section id="about" style="display:flex; flex-direction:column; gap:40px; padding:128px 128px 160px; background:#f5f7fc">
  <h2 style="font-family:Manrope, Arial, sans-serif; font-size:64px; font-weight:700; line-height:1.1; color:#2a1e5c">Company Overview</h2>
  <div style="display:flex; flex-direction:row; gap:64px; flex:1">
    <div style="display:flex; flex-direction:column; gap:24px; flex:1">
      <p style="font-family:Manrope, Arial, sans-serif; font-size:26px; font-weight:700; color:#150e31">Strategic locations for global coverage of time zones.</p>
      <img src="<MAP_URL>" alt="World map with Grepsr locations in the USA, Dubai and Nepal" style="width:1000px; height:427px; object-fit:contain">
      <div style="display:flex; flex-direction:row; gap:16px">
        <div style="display:flex; flex-direction:column; gap:6px; align-items:center; flex:1; padding:24px 8px; background:#ffffff; border:1px solid #e3e7f0; border-radius:12px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:40px; font-weight:800; color:#0f6ae8">10B+</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; text-align:center; color:#3c4358">Records / month</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:6px; align-items:center; flex:1; padding:24px 8px; background:#ffffff; border:1px solid #e3e7f0; border-radius:12px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:40px; font-weight:800; color:#0f6ae8">1,500+</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; color:#3c4358">Enterprises</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:6px; align-items:center; flex:1; padding:24px 8px; background:#ffffff; border:1px solid #e3e7f0; border-radius:12px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:40px; font-weight:800; color:#0f6ae8">99.5%</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; color:#3c4358">Data accuracy</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:6px; align-items:center; flex:1; padding:24px 8px; background:#ffffff; border:1px solid #e3e7f0; border-radius:12px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:40px; font-weight:800; color:#0f6ae8">14+ yrs</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; color:#3c4358">In business</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:6px; align-items:center; flex:1; padding:24px 8px; background:#ffffff; border:1px solid #e3e7f0; border-radius:12px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:40px; font-weight:800; color:#0f6ae8">24/7</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; color:#3c4358">Support</p>
        </div>
      </div>
    </div>
    <div style="width:600px; display:flex; flex-direction:column; gap:20px">
      <p style="font-family:Manrope, Arial, sans-serif; font-size:26px; font-weight:700; color:#150e31">Grepsr Milestone</p>
      <div style="display:flex; flex-direction:column; gap:20px; padding:0 0 0 28px; border-left:3px solid #d8e4fa">
        <div style="display:flex; flex-direction:column; gap:2px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:30px; font-weight:700; color:#0f6ae8">2012</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; line-height:1.3; color:#3c4358">Recognized among the top 15 startups in APAC region.</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:2px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:30px; font-weight:700; color:#0f6ae8">2017</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; line-height:1.3; color:#3c4358">Recorded 300% growth with 20k customers worldwide.</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:2px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:30px; font-weight:700; color:#0f6ae8">2020</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; line-height:1.3; color:#3c4358">Expanded globally into the US and MENA region, doubling the team size. Achieved 50k customers.</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:2px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:30px; font-weight:700; color:#0f6ae8">2024</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; line-height:1.3; color:#3c4358">Launched Pline, an AI-powered data extraction tool.</p>
        </div>
        <div style="display:flex; flex-direction:column; gap:2px">
          <p style="font-family:Manrope, Arial, sans-serif; font-size:30px; font-weight:700; color:#0f6ae8">2026</p>
          <p style="font-family:Manrope, Arial, sans-serif; font-size:24px; line-height:1.3; color:#3c4358">Pline AI – launched a web scraping API for hardest sites.</p>
        </div>
      </div>
    </div>
  </div>
  <p style="position:absolute; bottom:64px; left:128px; width:900px; font-family:Manrope, Arial, sans-serif; font-size:24px; color:#69718a">Proposal | <year> | Copyright © Grepsr</p>
  <p style="position:absolute; right:128px; bottom:64px; width:200px; font-family:Manrope, Arial, sans-serif; font-size:24px; text-align:right; color:#69718a">02</p>
</section>
```

### Additional slides
Only those agreed in the Step 2 plan, e.g. response to specific RFP questions, schema/sample output, pilot scope, infrastructure, or **Experience and references** (anonymized similar high-volume projects as cards with the retailer logo, headline number, unit and frequency pill; reference customers with their logo on a white tile, and "Points of contact provided based on mutual coordination").

## Step 4. Build

- **Deck:** create one Slides artifact (`type_url` = the Slides type, title `Grepsr x <Client> Proposal`), then follow the Slides SKILL.md that comes back: `project/deck.json` + one `project/slides/<id>.html` per slide, three slides per publish, publish label `v1`.
- **Design system:** install **SRP_Grepsr Design System** (https://claude.ai/artifact/B4hmNiatVa3HWSapf1gwBC) per the Slides skill. Colors: Indigo #2A1E5C (headings, dark panels, table headers), Blue #1276FF (accents, numbers), Ink #0F1B45 for text, off-white #F4F9FF / Slate-50 #F5F6FA content backgrounds, white cards with 12-20px radius. Hero gradient only on cover and closing; content slides are flat. RAG colors only for status. No colored left-border accent bars, no photography.
- **Font: Manrope only**, everywhere (headings 800/700, body 500, numbers 800, footer 500). `faces` in deck.json holds only Manrope; no Inter, IBM Plex Mono or other faces.
- **Icons:** only the Slides icon set (Activity Book Chart Chat Check CheckCircle Clock Cloud Code Database Globe GraduationCap Home Key Lightbulb Lightning Link Lock PaperPlane Play Search Settings Star ThumbsUp Tool Trust Users Verified Warning Wrench). For arrows use `x-shape kind="arrow-right"` about 2:1.
- **Infographics** (workflow, infrastructure, implementation strip): load `infographics-grepsr`. Hand-author on a 2x canvas (e.g. 3328 px wide for a full-width strip), Manrope, 7 px strokes, text at least 48 px so it shows at 24 px or more on the slide. No title inside the graphic. Build SVG, outlined SVG, PDF and PNG; crop the viewBox to content; upload the outlined SVG as an asset and place it under the live heading with `object-fit:contain`. Workflow: client -> Grepsr -> client ownership labels (plain text, no bubbles), decision diamonds for QA, retries and re-runs.
- **Logos:** retailer/marketplace logos from Wikimedia Commons; customer logos from the user or the customer's site; badges and ratings from grepsr.com, Capterra and G2. Use the built-in browser to capture them when they cannot be fetched directly; crop and upload as assets. Logos with dark marks go on a white tile when placed on a dark panel.

## Step 5. Check before delivering

- Every number traces to the input or the user.
- **RFP coverage check:** compare the deck against every mandatory response item in the RFP and report, in chat only, a table of item | covered / partial / missing | slide, followed by the inputs needed. Never add a compliance claim the user has not confirmed.
- No internal language, competitors, Pline (except the slide 2 milestones), tooling, contract-terms, liability or Next Steps slides.
- Slide 2 matches the template exactly and its map image loads.
- Render each new or heavily changed slide locally (Playwright, 1920x1080) and confirm nothing passes y 920, nothing overflows its card, no word breaks mid-word, and headings, fonts and footers are consistent across slides.

## Revisions

Re-read the slide, change only what was asked, publish with the next `vN` label. For artifact comments, reply in the comment's thread with what changed (one or two lines) and leave the thread for the user to resolve. Update the same term elsewhere in the deck and say so. If a slide is added or removed, renumber every footer.