#!/usr/bin/env python3
"""
verify_literature.py - Validates literature reviews and audits bibliography.
Extracts citation keys from LaTeX or Markdown drafts, checks against references.bib,
and verifies paper authenticity against scholarly registries (OpenAlex).
"""

import sys
import os
import re
import argparse
import json
import urllib.request
import urllib.parse
from typing import Set, Dict, List, Tuple

USER_AGENT = "AcademicCitationVerifier/1.0 (mailto:scholar.bot@openresearch.org)"

def extract_citations_from_text(text: str) -> Set[str]:
    r"""Finds all \cite{...}, \citep{...}, \citet{...}, and [@key] in text."""
    keys = set()
    # LaTeX citations: \cite{a,b}, \citep{c}, \citet{d}
    latex_matches = re.findall(r'\\cite[a-zA-Z*]*\{([^}]+)\}', text)
    for match in latex_matches:
        for k in match.split(','):
            cleaned = k.strip()
            if cleaned:
                keys.add(cleaned)
                
    # Pandoc / Markdown citations: [@key1; @key2] or [@key]
    md_matches = re.findall(r'\[@([a-zA-Z0-9_\-:]+)\]', text)
    for m in md_matches:
        keys.add(m.strip())
        
    return keys

def parse_bib_keys(bib_path: str) -> Dict[str, Dict[str, str]]:
    """Extracts citation keys and titles from a .bib file."""
    if not os.path.isfile(bib_path):
        return {}
    
    entries = {}
    with open(bib_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
        
    # Match @type{key, ...}
    raw_entries = re.findall(r'@\w+\s*\{\s*([^,]+),([^@]*?)\n\}', content, re.DOTALL)
    for key, body in raw_entries:
        key = key.strip()
        title_match = re.search(r'title\s*=\s*\{+([^}]+)\}+', body, re.IGNORECASE)
        title = title_match.group(1).strip() if title_match else ""
        year_match = re.search(r'year\s*=\s*\{*([0-9]{4})\}*', body, re.IGNORECASE)
        year = year_match.group(1).strip() if year_match else ""
        entries[key] = {"title": title, "year": year}
        
    return entries

def verify_paper_online(title: str) -> Tuple[bool, str]:
    """Query OpenAlex to check if the paper title actually exists."""
    if not title or len(title) < 10:
        return False, "Title too short or empty"
    query = urllib.parse.quote(title)
    url = f"https://api.openalex.org/works?search={query}&per_page=1"
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            results = data.get("results", [])
            if not results:
                return False, "Not found in registry"
            top_title = results[0].get("display_name", "")
            # Simple word overlap
            t1_words = set(re.findall(r'\w+', title.lower()))
            t2_words = set(re.findall(r'\w+', top_title.lower()))
            overlap = len(t1_words & t2_words) / max(len(t1_words), 1)
            if overlap >= 0.5:
                return True, f"Verified: {top_title} ({results[0].get('publication_year')})"
            else:
                return False, f"Low title match ({overlap:.2f}): Expected '{title}', found '{top_title}'"
    except Exception as e:
        return False, f"API error: {e}"

def main():
    parser = argparse.ArgumentParser(description="Literature Review Citation Auditor")
    parser.add_argument("--draft", "-d", required=True, help="Path to LaTeX or Markdown review draft")
    parser.add_argument("--bib", "-b", required=True, help="Path to references.bib file")
    parser.add_argument("--verify-online", action="store_true", help="Cross-verify paper titles against OpenAlex")
    
    args = parser.parse_args()
    
    if not os.path.exists(args.draft):
        print(f"Error: Draft file '{args.draft}' not found.")
        sys.exit(1)
    if not os.path.exists(args.bib):
        print(f"Error: Bib file '{args.bib}' not found.")
        sys.exit(1)
        
    with open(args.draft, "r", encoding="utf-8", errors="ignore") as f:
        draft_text = f.read()
        
    cited_keys = extract_citations_from_text(draft_text)
    bib_entries = parse_bib_keys(args.bib)
    
    print(f"==================================================")
    print(f"Literature Review Citation Audit")
    print(f"Draft: {args.draft}")
    print(f"Bib:   {args.bib}")
    print(f"Total citations cited in draft: {len(cited_keys)}")
    print(f"Total entries in .bib database: {len(bib_entries)}")
    print(f"==================================================\n")
    
    missing_in_bib = cited_keys - set(bib_entries.keys())
    unused_in_draft = set(bib_entries.keys()) - cited_keys
    
    if missing_in_bib:
        print(f"[CRITICAL FAIL] {len(missing_in_bib)} citation(s) in draft are MISSING from .bib:")
        for k in sorted(missing_in_bib):
            print(f"  ❌ \\cite{{{k}}}")
    else:
        print(f"✅ All {len(cited_keys)} draft citations cleanly resolved in .bib.")
        
    if unused_in_draft:
        print(f"\n[NOTE] {len(unused_in_draft)} entries in .bib are not cited in draft.")
        
    if args.verify_online:
        print(f"\nVerifying authenticity of cited papers via OpenAlex...")
        verified_count = 0
        failed_count = 0
        for k in cited_keys:
            if k in bib_entries:
                title = bib_entries[k]["title"]
                ok, msg = verify_paper_online(title)
                status = "✅" if ok else "⚠️"
                print(f"  {status} [{k}] {msg}")
                if ok:
                    verified_count += 1
                else:
                    failed_count += 1
        print(f"\nVerification complete: {verified_count} verified, {failed_count} suspicious/unmatched.")

if __name__ == "__main__":
    main()
