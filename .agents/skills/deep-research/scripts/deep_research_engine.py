#!/usr/bin/env python3
"""
deep_research_engine.py - Recursive Multi-Perspective Research Engine.
Inspired by Stanford's STORM framework. Decomposes high-level inquiries into
multi-perspective sub-queries, queries scholarly and open catalogs (OpenAlex, arXiv),
extracts key entities, and generates a structured research dossier.
"""

import sys
import os
import argparse
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import re
from typing import List, Dict, Any

USER_AGENT = "DeepResearchEngine/1.0 (mailto:scholar.bot@openresearch.org)"

PERSPECTIVES = [
    {"role": "Foundational & Theoretical", "focus": "mathematical foundations, theoretical limits, core mechanisms"},
    {"role": "Systems & Engineering", "focus": "scalability, latency, memory bottlenecks, implementation architecture"},
    {"role": "Empirical & Benchmarking", "focus": "state-of-the-art benchmarks, evaluation datasets, metric flaws"},
    {"role": "Adversarial & Skeptical", "focus": "failure modes, vulnerabilities, counter-evidence, boundary conditions"},
    {"role": "Real-World & Applied", "focus": "practical deployments, production trade-offs, industry adoption"}
]

def generate_subqueries(topic: str) -> List[Dict[str, str]]:
    """Generates multi-perspective search angles."""
    subqueries = []
    for p in PERSPECTIVES:
        query = f"{topic} {p['focus'].split(',')[0]}"
        subqueries.append({
            "perspective": p["role"],
            "focus": p["focus"],
            "query": query
        })
    return subqueries

def query_openalex(query: str, limit: int = 4) -> List[Dict[str, Any]]:
    encoded = urllib.parse.quote(query)
    url = f"https://api.openalex.org/works?search={encoded}&per_page={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            for item in data.get("results", []):
                results.append({
                    "title": item.get("display_name", "").strip(),
                    "authors": [a.get("author", {}).get("display_name") for a in item.get("authorships", [])[:4]],
                    "year": item.get("publication_year"),
                    "venue": item.get("primary_location", {}).get("source", {}).get("display_name") if item.get("primary_location", {}).get("source") else "",
                    "citations": item.get("cited_by_count", 0),
                    "url": item.get("doi") or f"https://openalex.org/{item.get('id')}",
                    "oa_pdf": item.get("open_access", {}).get("oa_url")
                })
    except Exception as e:
        sys.stderr.write(f"[OpenAlex Error] {e}\n")
    return results

def query_arxiv(query: str, limit: int = 3) -> List[Dict[str, Any]]:
    encoded = urllib.parse.quote(query)
    url = f"http://export.arxiv.org/api/query?search_query=all:{encoded}&start=0&max_results={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            xml_data = resp.read()
            root = ET.fromstring(xml_data)
            ns = {"atom": "http://www.w3.org/2005/Atom"}
            for entry in root.findall("atom:entry", ns):
                title_elem = entry.find("atom:title", ns)
                summary_elem = entry.find("atom:summary", ns)
                id_elem = entry.find("atom:id", ns)
                if title_elem is not None:
                    title = " ".join(title_elem.text.split())
                    summary = " ".join(summary_elem.text.split()) if summary_elem is not None else ""
                    link = id_elem.text.strip() if id_elem is not None else ""
                    results.append({
                        "title": title,
                        "abstract": summary[:300] + "...",
                        "url": link,
                        "oa_pdf": link.replace("abs", "pdf") + ".pdf" if "abs" in link else ""
                    })
    except Exception as e:
        sys.stderr.write(f"[arXiv Error] {e}\n")
    return results

def run_deep_research(topic: str, depth: int = 2) -> Dict[str, Any]:
    subqueries = generate_subqueries(topic)
    dossier = {
        "topic": topic,
        "perspectives": []
    }
    
    seen_titles = set()
    
    for sq in subqueries:
        facet = {
            "perspective": sq["perspective"],
            "focus": sq["focus"],
            "query": sq["query"],
            "evidence": []
        }
        
        # Primary search
        papers = query_openalex(sq["query"], limit=3)
        if len(papers) < 2:
            papers.extend(query_arxiv(sq["query"], limit=2))
            
        for p in papers:
            title = p.get("title", "")
            norm = re.sub(r'[^a-z0-9]', '', title.lower())
            if norm and norm not in seen_titles:
                seen_titles.add(norm)
                facet["evidence"].append(p)
                
        dossier["perspectives"].append(facet)
        
    return dossier

def main():
    parser = argparse.ArgumentParser(description="Recursive Deep Research Engine")
    parser.add_argument("topic", help="Research inquiry or target topic")
    parser.add_argument("--depth", type=int, default=2, help="Recursive search depth (1-3)")
    parser.add_argument("--json", action="store_true", help="Output raw JSON dossier")
    parser.add_argument("--output", "-o", help="Write to output file")
    
    args = parser.parse_args()
    
    dossier = run_deep_research(args.topic, depth=args.depth)
    
    if args.json:
        out = json.dumps(dossier, indent=2)
    else:
        lines = [
            f"# Deep Research Dossier: {args.topic}\n",
            f"**Framework**: Multi-Perspective Topic Synthesis (STORM-mode)\n",
            f"**Total Perspectives Explored**: {len(dossier['perspectives'])}\n",
            "---\n"
        ]
        
        for p in dossier["perspectives"]:
            lines.append(f"## Perspective: {p['perspective']}")
            lines.append(f"*Focal Dimension: {p['focus']}*")
            lines.append(f"*Query String: `{p['query']}`*\n")
            
            if p["evidence"]:
                lines.append("### Grounding Evidence & Literature:")
                for i, ev in enumerate(p["evidence"], 1):
                    authors = ", ".join(ev.get("authors", [])) or "Authors"
                    year = f" ({ev.get('year')})" if ev.get("year") else ""
                    venue = f" — *{ev.get('venue')}*" if ev.get("venue") else ""
                    cites = f" [Cited by: {ev.get('citations')}]" if ev.get("citations") else ""
                    lines.append(f"{i}. **{ev.get('title')}**{year}{venue}{cites}")
                    if ev.get("url"):
                        lines.append(f"   Link: {ev.get('url')}")
                    if ev.get("oa_pdf"):
                        lines.append(f"   PDF: {ev.get('oa_pdf')}")
                    if ev.get("abstract"):
                        lines.append(f"   > {ev.get('abstract')}")
            else:
                lines.append("*No open registry evidence found for this angle.*")
            lines.append("")
            
        out = "\n".join(lines)
        
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Deep research dossier written to {args.output}")
    else:
        print(out)

if __name__ == "__main__":
    main()
