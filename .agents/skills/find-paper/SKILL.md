---
name: find-paper
description: Connects to scholarly providers (arXiv, OpenAlex, Semantic Scholar, Crossref) to search, verify, and retrieve genuine academic papers with full metadata, open-access PDFs, and BibTeX citations. Use when the user asks to find papers, search arXiv, retrieve citations, lookup literature, or runs /find-paper.
---

# Find Paper (`/find-paper`)

A multi-provider scholarly discovery skill that searches academic databases, validates genuine publication records, retrieves verified open-access PDFs, and produces valid BibTeX entries without hallucinations.

## Key Capabilities
1. **Multi-Provider Scholarly Search**:
   - **OpenAlex API** (250M+ open catalog spanning computer science, medicine, social sciences, physics).
   - **arXiv API** (Pre-prints in AI/ML, NLP, Computer Vision, Math, Physics).
   - **Crossref API** (Global DOI registry for published journals, IEEE, ACM, Springer, Elsevier).
   - **Semantic Scholar** (Citation graphs, influence metrics, TLDRs).
2. **Zero-Hallucination Guarantee**: Every returned paper includes a verified external ID (arXiv ID, DOI, or OpenAlex ID), real authors, year, and direct DOI/PDF links.
3. **BibTeX Ready**: Produces clean, sanitized BibTeX entries matching academic standards for direct inclusion into `.bib` files.

---

## Quick Usage

### In-Agent Execution
When the user invokes `/find-paper <query>` or asks for research papers:
1. Run the search script with the query:
   ```bash
   python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "<query>" -n 10 -f markdown
   ```
2. Or generate ready-to-use BibTeX citations:
   ```bash
   python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "<query>" -n 5 -f bibtex -o references.bib
   ```
3. Or return JSON for automated tool chaining:
   ```bash
   python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "<query>" -n 5 -f json
   ```

---

## CLI Options

| Argument | Description | Default |
|---|---|---|
| `-q`, `--query` | Paper title, topic, author name, or research keywords | *Required* |
| `-n`, `--limit` | Maximum number of papers to return | `10` |
| `-p`, `--provider` | Target provider (`all`, `openalex`, `arxiv`, `crossref`) | `all` |
| `-f`, `--format` | Output format (`markdown`, `bibtex`, `json`) | `markdown` |
| `-o`, `--output` | Destination file path to save results | `stdout` |

---

## Best Practices for Research Retrieval

1. **Specific Queries Over Broad Keywords**:
   - ❌ "ai paper"
   - ✅ "multi-agent automated research paper generation latex benchmark"
2. **Title Verification Mode**:
   - When verifying whether a specific paper exists:
     ```bash
     python3 ~/.agents/skills/find-paper/scripts/search_papers.py -q "PaperOrchestra: A Multi-Agent Framework for Automated AI Research Paper Writing" -n 1
     ```
3. **Paper Downloader & Reader**:
   - For arXiv papers, access the full PDF directly using the returned `pdf_url` (e.g. `https://arxiv.org/pdf/2604.05018.pdf`).
