---
name: write-literature
description: Synthesizes a comprehensive, publication-grade academic Literature Review from research topics, seed papers, or raw materials. Employs multi-perspective thematic mapping, synthesis matrices, critical gap analysis, and citation auditing. Use when drafting Related Work, survey papers, state-of-the-art syntheses, or when the user runs /write-literature.
---

# Write Literature Review (`/write-literature`)

An academic literature review skill inspired by Stanford's STORM multi-perspective synthesis and Google Research's PaperOrchestra. Transforms disparate research papers into an organized, critical, and publication-ready literature review.

---

## The Literature Review Standard

A top-tier academic literature review is **never a sequential laundry list** (e.g., *"Author A did X. Author B did Y."*). It is an **epistemic synthesis** that:
1. **Categorizes by Paradigm & Theme**: Clusters prior art into competing technical traditions or chronological waves.
2. **Employs a Synthesis Matrix**: Tabulates methods against explicit evaluation axes, assumptions, benchmarks, and known limitations.
3. **Engages in Dialectical Critique**: Contrasts why Method A fails where Method B succeeds, and what core trade-offs (e.g., computational budget vs. expressivity) remain unresolved.
4. **Isolates the Research Gap**: Concludes each thematic cluster with the exact unsolved problem that motivates current work.
5. **Zero Hallucinated Citations**: Every single assertion maps to an authenticated publication verified via scholarly registries.

---

## 5-Phase Workflow

### Phase 1: Topic Discovery & Bibliography Assembly
1. Extract the core research questions, methods, and target conference/journal style.
2. Search and assemble 15–30 landmark and contemporary publications using the `find-paper` utility:
   ```bash
   python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "<topic>" -n 20 -f bibtex -o references.bib
   ```
3. Read abstracts, key claims, and empirical results.

### Phase 2: Synthesis Matrix Construction
Before drafting prose, construct an explicit Markdown or LaTeX synthesis matrix:

```markdown
| Paradigm / Approach | Landmark Papers | Core Assumptions | Datasets / Baselines | Key Strengths | Failure Modes & Open Gaps |
|---|---|---|---|---|---|
| Rule-Based / Symbolic | Smith et al. (2020) | Closed-world domain | Benchmark-A | High interpretability | Poor scalability to open web |
| Single-Agent LLM | Jones et al. (2023) | Prompt engineering suffices | MMLU, GSM8K | Zero-shot versatility | Hallucinations, context saturation |
| Multi-Agent Debate | Song et al. (2026) | Adversarial peer review | PaperWritingBench | Self-correcting, rigorous | High API latency, consensus stalls |
```

### Phase 3: Thematic Outlining
Structure the review into 3–5 logical sections:
1. **Foundations & Historical Evolution**: How the field arrived at the current formulation.
2. **Taxonomy of Modern Approaches**: Grouped by mechanism (e.g., Model Architectures, Loss Formulations, Agent Topologies).
3. **Empirical Benchmarks & Evaluation Paradigms**: Datasets used, metrics scrutinized, and evaluation inconsistencies.
4. **Open Challenges & Critical Gaps**: What remains unaddressed in existing literature.

### Phase 4: Academic Drafting (The Anti-Slop Standard)
Adhere to the rigorous scholarly tone (following Lauren Tan's `poteto-mode` unslop rules):
- ❌ **Reject AI filler words**: Avoid "pivotal", "delve", "testament", "beacon", "in a world where", "harnessing the power of".
- ✅ **Emphasize concrete mechanisms**: *"Vaswani et al. replace recurrent connections with scaled dot-product attention, reducing sequential training bottlenecks from $O(N)$ to $O(1)$ parallel operations."*
- ✅ **Use active academic synthesis**: *"While Jones et al. argue for parametric memory retrieval, recent empirical audits by Chen et al. demonstrate that non-parametric retrieval yields a 14% lower hallucination rate under domain shift."*

### Phase 5: Verification & Citation Audit
Run the automated citation auditor against `references.bib`:
```bash
python3 ~/.agents/skills/write-literature/scripts/verify_literature.py -d draft.tex -b references.bib --verify-online
```
- Verify that 100% of `\cite{...}` keys in the text resolve in the `.bib` file.
- Verify online that paper titles correspond to genuine publications in scholarly registries.
