---
name: deep-research
description: Conducts exhaustive, recursive multi-perspective deep research on any scientific or technical inquiry. Implements Stanford's STORM methodology (Synthesis of Topic Outlines through Retrieval and Multi-perspective Questioning) to query open scholarly registries, resolve contradictory claims, follow citation trees, and synthesize publication-grade research dossiers. Use when asked for deep research, extensive topic investigation, recursive search, or when the user runs /deep-research.
---

# Deep Research (`/deep-research`)

An autonomous, recursive deep-research skill implementing Stanford's **STORM** architecture (*Synthesis of Topic Outlines through Retrieval and Multi-perspective Question Asking*) and modern multi-agent investigative workflows.

---

## Why Deep Research Over Standard RAG?

Standard RAG suffers from **single-turn retrieval bias**: it runs one keyword search, takes top-$k$ snippets, and synthesizes a superficial summary. 

**STORM Deep Research** executes a **4-Phase Recursive Discovery Cycle**:
1. **Multi-Perspective Questioning**: Decomposes the topic into 5 distinct inquiry dimensions (Foundational/Theoretical, Systems/Engineering, Empirical/Benchmarks, Adversarial/Failure Modes, and Real-World Deployments).
2. **Recursive Search Tree**: Queries open scholarly catalogs (OpenAlex, arXiv), extracts emergent entities, and spawns targeted sub-queries.
3. **Contradiction Resolution**: Contrasts competing claims across different research groups, identifying where empirical evidence contradicts theoretical claims.
4. **Structured Dossier Synthesis**: Produces deep-dive research reports with executive summaries, taxonomic comparison tables, open frontiers, and verified source provenance.

---

## Quick Usage

### In-Agent Execution
When the user invokes `/deep-research <inquiry>` or requests an exhaustive topic deep-dive:
1. Run the recursive deep-research engine:
   ```bash
   python3 ~/.agents/skills/deep-research/scripts/deep_research_engine.py "<topic>" --depth 2 -o dossier.md
   ```
2. Or export raw JSON for programmatic synthesis:
   ```bash
   python3 ~/.agents/skills/deep-research/scripts/deep_research_engine.py "<topic>" --depth 2 --json -o dossier.json
   ```

---

## 4-Phase Deep Research Protocol

### Phase 1: Perspective Brainstorming
Deconstruct the target subject through 5 expert lenses:
- **Foundational**: What are the underlying mathematical principles and theoretical bounds?
- **Systems & Architecture**: How do compute, memory, communication, and latency scale?
- **Empirical State-of-the-Art**: Which benchmarks define progress, and what metric flaws exist?
- **Adversarial / Skeptical**: What are the failure modes, cherry-picked baselines, and security risks?
- **Applied & Real-World**: How does this operate in production or industry settings?

### Phase 2: Recursive Deep Search & Entity Extraction
- For each perspective, fetch verified scholarly papers and open-access PDFs.
- Read abstracts and extracts, identify key concepts, authors, and competing baselines.
- For every ambiguous or contested claim, spawn a secondary sub-query.

### Phase 3: Evidence Weighting & Dialectical Synthesis
Cross-check findings against two core criteria:
1. **Empirical Grounding**: Do the reported metrics hold across multiple independent seeds/datasets?
2. **Methodological Validity**: Are comparisons fair, or was a baseline artificially crippled?

### Phase 4: Final Long-Form Report Structure
A full deep-research synthesis report includes:
1. **Executive Summary**: Core takeaway, breakthrough, and current maturity.
2. **Thematic Taxonomy**: High-level map of competing technical paradigms.
3. **Multi-Perspective Analysis**: Deep-dive into each of the 5 inquiry dimensions.
4. **Evidence & Synthesis Matrix**: Comparison of key papers, metrics, and trade-offs.
5. **Open Controversies & Research Frontiers**: The unanswered questions in the field.
6. **Verified Bibliography**: Full DOI, open-access PDF links, and BibTeX keys.
