---
name: write-fullpaper
description: End-to-end academic research paper authoring pipeline that converts research ideas, experimental notes, and logs into a camera-ready LaTeX publication (IEEE, ACM, NeurIPS, ICLR style). Includes outline planning, diagram directives, mathematical formulation, booktabs tables, verified BibTeX, and automated compilation checks. Use when asked to write a full research paper, conference paper, journal submission, or when the user runs /write-fullpaper.
---

# Write Full Paper (`/write-fullpaper`)

A publication-grade academic writing pipeline implementing Google Research's **PaperOrchestra** architecture (arXiv:2604.05018) and IEEE/ACM academic writing workflows. Transforms unstructured experimental notes and ideas into a complete, camera-ready LaTeX manuscript.

---

## The PaperOrchestra 5-Step Pipeline

```
[Raw Idea + Experiment Log]
             │
             ▼
   Step 1: Outline Plan (Research Question, Mathematical Notations, Visuals Plan)
             │
       ┌─────┴─────┐
       ▼           ▼
Step 2: Figures    Step 3: Verified Literature
& Tables (booktabs)        (via find-paper & .bib)
       └─────┬─────┘
             │
             ▼
   Step 4: Section-by-Section LaTeX Drafting (IEEE / ACM)
             │
             ▼
   Step 5: LaTeX Compilation & Linting (check_latex.py -> PDF)
```

---

## Step-by-Step Execution Guide

### Step 1: Pre-Writing Outline Plan
Before writing raw prose, generate a comprehensive planning blueprint:
1. **Core Problem & Novel Insight**: What single barrier does this paper overcome?
2. **Key Contributions**: Formulate 3 distinct, non-overlapping claims (e.g., architectural innovation, theoretical proof, empirical state-of-the-art).
3. **Notation Table**: Define all mathematical symbols ($x, \theta, \mathcal{L}, \mathcal{D}$).
4. **Figure & Table Plan**: Define exactly which figures will demonstrate architecture and which tables will report benchmarks.

### Step 2: Generate Tables & Publication Visuals
1. **Table Standards**:
   - Always use `booktabs` with `\toprule`, `\midrule`, and `\bottomrule`.
   - **Never** use vertical bars (`|`) or repeated horizontal rules (`\hline`).
   - Bold top-performing numbers (`\textbf{...}`), underline second best.
2. **Figure Standards**:
   - Save figures as vector PDFs or high-DPI PNGs (`300+ DPI`).
   - Write self-contained, descriptive captions that explain the trend, not just the title.

### Step 3: Verified Literature & BibTeX Bank
Gather verified references using `find-paper`:
```bash
python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "<topic>" -n 25 -f bibtex -o references.bib
```
- Ensure zero hallucinated paper keys.
- Every citation key must exist in `references.bib`.

### Step 4: Section-by-Section Manuscript Drafting
Draft the complete paper in LaTeX using the provided starter templates:
- Template location: `~/.agents/skills/write-fullpaper/templates/general_article.tex`

#### Required Sections:
1. **Abstract**: Problem (1-2 sentences), Mechanism (2 sentences), Empirical Results with concrete metrics (2 sentences), Implication (1 sentence).
2. **Introduction**: Context, motivation, specific failure modes of existing methods, proposed paradigm, summary of contributions.
3. **Related Work**: Thematic synthesis (use `/write-literature` patterns).
4. **Methodology**: Formal system model, mathematical formulations, loss functions, algorithm pseudocode.
5. **Experimental Setup**: Datasets, evaluation metrics, baseline implementations, training/hardware parameters.
6. **Results & Analysis**: Main benchmark tables, scaling curves, statistical significance.
7. **Ablation Studies**: Component-wise ablations verifying each contribution independently.
8. **Discussion & Limitations**: Honest discussion of edge cases, boundary conditions, and societal impacts.
9. **Conclusion**: Summary and future roadmap.

### Step 5: LaTeX Linting & Automated Compilation
Run the LaTeX linter to verify syntax, unclosed braces, broken references, and compile the final PDF:
```bash
python3 ~/.agents/skills/write-fullpaper/scripts/check_latex.py paper.tex --compile
```
- Check that all `\label{...}` and `\ref{...}` pairs align.
- Verify `pdflatex` or `latexmk` compiles with zero fatal errors.
