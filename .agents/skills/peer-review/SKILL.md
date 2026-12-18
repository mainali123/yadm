---
name: peer-review
description: Multi-agent, multi-pass academic peer review system simulating up to 50 review iterations or a cross-model jury panel (Gemini, Codex, Copilot, GLM, OpenCode). Evaluates papers against top-tier conference standards (ICLR, NeurIPS, IEEE) with calibrated rubrics (Soundness, Contribution, Presentation 1-10), adversarial stress-testing, and strict accept/revert modification gates. Use when asked to review a paper, critique a manuscript, run simulated peer review, or when the user runs /peer-review.
---

# Peer Review (`/peer-review`)

A multi-agent academic peer review system inspired by Theo's `council` pattern, Sakana AI's `Automated Reviewer`, and PaperOrchestra's `Content Refinement Agent` (arXiv:2604.05018). Evaluates, scores, and iteratively refines manuscripts through multi-persona scrutiny and iterative review passes.

---

## The Multi-Agent Council Architecture

Rather than a generic review, papers are reviewed by a **4-Persona Adversarial Panel**:

1. **The Methodology Hawk**:
   - Scrutinizes mathematical proofs, theorem validity, architecture definitions, and loss formulations.
   - Demands explicit notation tables and flags hand-waving assumptions.
2. **The Statistical & Empirical Skeptic**:
   - Inspects error bars, standard deviations across seeds, sample sizes, and hyperparameter tuning fairness.
   - Checks whether baselines were tuned with equal computational budget.
3. **The Novelty & Literature Juror**:
   - Assesses the true marginal delta over prior work.
   - Detects missing landmark papers, unfair comparisons, and ungrounded novelty claims.
4. **The Clarity & Anti-Slop Auditor** (Lauren Tan / `poteto-mode`):
   - Strips academic fluff, empty buzzwords ("delve", "testament", "beacon", "pivotal", "in a world where").
   - Enforces active, precise prose and professional `booktabs` table standards.

---

## The 50-Pass / N-Pass Iteration Framework

When running an extensive review loop (up to 50 passes), the agent executes structured batches:

```
┌─────────────────────────────────────────────────────────────┐
│ Passes 01–10: Macro Architecture & Hypothesis Validation    │
│ Passes 11–20: Literature Grounding & Citation Parity Audit  │
│ Passes 21–30: Mathematical Rigor & Notation Consistency     │
│ Passes 31–40: Empirical Transparency, Tables & Captions     │
│ Passes 41–50: Adversarial Devil's Advocate Stress Testing   │
└─────────────────────────────────────────────────────────────┘
```

### The Strict Accept/Revert Gate (PaperOrchestra Rule)
After generating critiques for each pass:
1. Apply targeted atomic edits to the LaTeX/Markdown draft.
2. Re-run `evaluate_paper.py`.
3. **Accept**: Keep the edit if the overall score improves or sub-scores resolve without regression.
4. **Revert**: If an edit introduces ambiguity, compile errors, or score drops, revert immediately.

---

## Automated Review Evaluation CLI

Run the automated peer reviewer on any manuscript:
```bash
python3 ~/.agents/skills/peer-review/scripts/evaluate_paper.py paper.tex
```

### Output Rubric (ICLR/NeurIPS Calibration)
- **Overall Score (1–10)**:
  - `9–10`: Groundbreaking work, award candidate.
  - `7–8`: Strong accept, minor polish.
  - `5–6`: Borderline / weak accept, requires addressing specific weaknesses.
  - `1–4`: Reject, fundamental methodological or presentation flaws.
- **Soundness (1–4)**: Mathematical correctness and experimental fairness.
- **Contribution (1–4)**: Genuine delta over state-of-the-art.
- **Presentation (1–4)**: Layout, typography, booktabs tables, and zero-slop prose.

---

## Multi-Model Panel Execution

When multiple models/engines are available (such as Gemini 3.8 Flash High, Codex / Luna, Copilot, GLM, or OpenCode):
1. **Model A (Lead Reviewer)**: Generates detailed section-by-section objections.
2. **Model B (Devil's Advocate)**: Challenges the paper's central claims and tests baseline weaknesses.
3. **Model C (Meta-Reviewer / AC)**: Synthesizes individual reviewer reports into a final decision matrix and prioritized revision action items.
