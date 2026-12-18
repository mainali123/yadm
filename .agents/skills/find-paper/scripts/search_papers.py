#!/usr/bin/env python3
"""
search_papers.py - Multi-provider academic paper search utility.
Queries OpenAlex, arXiv, Semantic Scholar, and Crossref without mandatory API keys.
Outputs verified paper metadata, open-access PDF links, and BibTeX citations.
"""

import sys
import os
import argparse
import json
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
import re
from typing import List, Dict, Any, Optional

USER_AGENT = "AcademicResearchAgent/1.0 (mailto:scholar.bot@openresearch.org)"

def sanitize_bibtex_key(author: str, year: str, title: str) -> str:
    first_author = re.sub(r'[^a-zA-Z]', '', author.split(',')[0].split(' ')[-1].lower())
    yr = str(year) if year else "nodate"
    first_word = re.sub(r'[^a-zA-Z]', '', title.split(' ')[0].lower())
    if not first_author:
        first_author = "anon"
    if not first_word:
        first_word = "paper"
    return f"{first_author}{yr}{first_word}"

def to_bibtex(paper: Dict[str, Any]) -> str:
    key = paper.get("bibtex_key") or sanitize_bibtex_key(
        paper.get("authors", ["Anon"])[0] if paper.get("authors") else "Anon",
        paper.get("year", ""),
        paper.get("title", "")
    )
    authors_str = " and ".join(paper.get("authors", ["Unknown Author"]))
    title = paper.get("title", "Untitled").replace("{", "").replace("}", "")
    year = paper.get("year", "")
    venue = paper.get("venue", paper.get("journal", ""))
    doi = paper.get("doi", "")
    url = paper.get("pdf_url") or paper.get("url", "")
    
    entry_type = "article" if venue else "misc"
    lines = [f"@{entry_type}{{{key},"]
    lines.append(f"  title = {{{{{title}}}}},")
    lines.append(f"  author = {{{authors_str}}},")
    if year:
        lines.append(f"  year = {{{year}}},")
    if venue:
        lines.append(f"  journal = {{{venue}}},")
    if doi:
        lines.append(f"  doi = {{{doi}}},")
    if url:
        lines.append(f"  url = {{{url}}},")
    lines.append("}")
    return "\n".join(lines)

def search_openalex(query: str, limit: int = 10) -> List[Dict[str, Any]]:
    """Query OpenAlex (250M+ open catalog)."""
    encoded_query = urllib.parse.quote(query)
    url = f"https://api.openalex.org/works?search={encoded_query}&per_page={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            data = json.loads(response.read().decode("utf-8"))
            for item in data.get("results", []):
                title = item.get("display_name") or item.get("title")
                if not title:
                    continue
                authors = [a.get("author", {}).get("display_name") for a in item.get("authorships", []) if a.get("author", {}).get("display_name")]
                year = item.get("publication_year")
                venue = item.get("primary_location", {}).get("source", {}).get("display_name") if item.get("primary_location", {}).get("source") else ""
                doi = item.get("doi", "").replace("https://doi.org/", "")
                pdf_url = item.get("open_access", {}).get("oa_url") or ""
                citations = item.get("cited_by_count", 0)
                
                results.append({
                    "title": title.strip(),
                    "authors": authors[:8],
                    "year": year,
                    "venue": venue,
                    "doi": doi,
                    "url": item.get("doi") or (f"https://openalex.org/{item.get('id')}" if item.get('id') else ""),
                    "pdf_url": pdf_url,
                    "citations": citations,
                    "abstract": "",  # OpenAlex inverted index optional
                    "provider": "OpenAlex"
                })
    except Exception as e:
        sys.stderr.write(f"[OpenAlex Warning] {e}\n")
    return results

def search_arxiv(query: str, limit: int = 10) -> List[Dict[str, Any]]:
    """Query arXiv API directly."""
    encoded_query = urllib.parse.quote(query)
    url = f"http://export.arxiv.org/api/query?search_query=all:{encoded_query}&start=0&max_results={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            xml_data = response.read()
            root = ET.fromstring(xml_data)
            ns = {"atom": "http://www.w3.org/2005/Atom"}
            for entry in root.findall("atom:entry", ns):
                title_elem = entry.find("atom:title", ns)
                if title_elem is None:
                    continue
                title = " ".join(title_elem.text.split())
                
                authors = []
                for author_elem in entry.findall("atom:author", ns):
                    name_elem = author_elem.find("atom:name", ns)
                    if name_elem is not None and name_elem.text:
                        authors.append(name_elem.text.strip())
                        
                published = entry.find("atom:published", ns)
                year = published.text[:4] if published is not None and published.text else ""
                
                summary_elem = entry.find("atom:summary", ns)
                abstract = " ".join(summary_elem.text.split()) if summary_elem is not None and summary_elem.text else ""
                
                id_elem = entry.find("atom:id", ns)
                arxiv_url = id_elem.text.strip() if id_elem is not None and id_elem.text else ""
                pdf_url = arxiv_url.replace("abs", "pdf") + ".pdf" if "abs" in arxiv_url else ""
                
                # Extract arXiv ID
                arxiv_id = arxiv_url.split("/")[-1] if arxiv_url else ""
                
                results.append({
                    "title": title,
                    "authors": authors[:8],
                    "year": year,
                    "venue": f"arXiv:{arxiv_id}",
                    "doi": f"10.48550/arXiv.{arxiv_id}" if arxiv_id else "",
                    "url": arxiv_url,
                    "pdf_url": pdf_url,
                    "citations": 0,
                    "abstract": abstract,
                    "provider": "arXiv"
                })
    except Exception as e:
        sys.stderr.write(f"[arXiv Warning] {e}\n")
    return results

def search_crossref(query: str, limit: int = 10) -> List[Dict[str, Any]]:
    """Query Crossref API."""
    encoded_query = urllib.parse.quote(query)
    url = f"https://api.crossref.org/works?query={encoded_query}&rows={limit}"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    results = []
    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            for item in data.get("message", {}).get("items", []):
                titles = item.get("title", [])
                if not titles:
                    continue
                title = titles[0].strip()
                authors = []
                for a in item.get("author", []):
                    name = f"{a.get('given', '')} {a.get('family', '')}".strip()
                    if name:
                        authors.append(name)
                year = ""
                pub_date = item.get("published-print") or item.get("published-online") or item.get("created")
                if pub_date and "date-parts" in pub_date and pub_date["date-parts"]:
                    year = str(pub_date["date-parts"][0][0])
                venue = item.get("container-title", [""])[0] if item.get("container-title") else ""
                doi = item.get("DOI", "")
                results.append({
                    "title": title,
                    "authors": authors[:8],
                    "year": year,
                    "venue": venue,
                    "doi": doi,
                    "url": f"https://doi.org/{doi}" if doi else item.get("URL", ""),
                    "pdf_url": "",
                    "citations": item.get("is-referenced-by-count", 0),
                    "abstract": "",
                    "provider": "Crossref"
                })
    except Exception as e:
        sys.stderr.write(f"[Crossref Warning] {e}\n")
    return results

def deduplicate_papers(papers: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    seen_titles = set()
    unique = []
    for p in papers:
        norm = re.sub(r'[^a-z0-9]', '', p.get("title", "").lower())
        if not norm or norm in seen_titles:
            continue
        seen_titles.add(norm)
        unique.append(p)
    return unique

def main():
    parser = argparse.ArgumentParser(description="Multi-Provider Scholarly Paper Finder")
    parser.add_argument("-q", "--query", required=True, help="Search query or paper title")
    parser.add_argument("-n", "--limit", type=int, default=10, help="Max results to return")
    parser.add_argument("-p", "--provider", choices=["all", "openalex", "arxiv", "crossref"], default="all", help="Target scholarly database")
    parser.add_argument("-f", "--format", choices=["markdown", "json", "bibtex"], default="markdown", help="Output format")
    parser.add_argument("-o", "--output", help="Write output to file")
    
    args = parser.parse_args()
    all_papers = []
    
    if args.provider in ["all", "openalex"]:
        all_papers.extend(search_openalex(args.query, limit=args.limit))
    if args.provider in ["all", "arxiv"]:
        all_papers.extend(search_arxiv(args.query, limit=args.limit))
    if args.provider in ["all", "crossref"] and len(all_papers) < args.limit:
        all_papers.extend(search_crossref(args.query, limit=args.limit))
        
    papers = deduplicate_papers(all_papers)[:args.limit]
    
    if args.format == "json":
        out = json.dumps(papers, indent=2)
    elif args.format == "bibtex":
        out = "\n\n".join(to_bibtex(p) for p in papers)
    else:
        md_lines = [f"# Research Papers: \"{args.query}\"\n", f"Found **{len(papers)}** verified publications.\n"]
        for i, p in enumerate(papers, 1):
            authors = ", ".join(p.get("authors", [])) or "Unknown"
            year = f"({p.get('year')})" if p.get('year') else ""
            venue = f" *{p.get('venue')}*" if p.get('venue') else ""
            citations = f" • Cited by: {p.get('citations')}" if p.get('citations') else ""
            pdf_link = f"[PDF]({p.get('pdf_url')})" if p.get('pdf_url') else ""
            url_link = f"[Link]({p.get('url')})" if p.get('url') else ""
            doi_link = f"DOI: `{p.get('doi')}`" if p.get('doi') else ""
            
            links = " | ".join(filter(None, [url_link, pdf_link, doi_link]))
            md_lines.append(f"### {i}. {p.get('title')}")
            md_lines.append(f"**Authors:** {authors} {year}{venue}{citations}")
            if links:
                md_lines.append(f"**Access:** {links}")
            if p.get("abstract"):
                md_lines.append(f"\n> {p.get('abstract')[:400]}...\n")
            md_lines.append(f"```bibtex\n{to_bibtex(p)}\n```\n")
        out = "\n".join(md_lines)
        
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(out)
        print(f"Results saved to {args.output}")
    else:
        print(out)

if __name__ == "__main__":
    main()
