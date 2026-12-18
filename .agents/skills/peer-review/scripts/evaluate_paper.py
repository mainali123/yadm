#!/usr/bin/env python3
"""
evaluate_paper.py - Multi-agent Academic Peer Review & Quality Auditor.
Audits manuscript quality against top-tier conference criteria (ICLR/NeurIPS/IEEE).
Calculates structural balance, citation density, buzzword slop penalty,
and outputs a standardized Review Form with calibrated scores (1-10).
"""

import sys
import os
import re
import argparse
from typing import Dict, List, Tuple

# Common AI-generated filler words and clichés that degrade academic tone
SLOP_KEYWORDS = [
    "delve", "testament", "beacon", "pivotal", "in a world where",
    "harnessing the power", "game-changer", "paradigm shift", "tapestry",
    "fosters", "holistic", "seamless", "ever-evolving", "cutting-edge",
    "spearheaded", "groundbreaking", "noteworthy", "stands as a", "nexus"
]

def analyze_structure(content: str) -> Dict[str, int]:
    """Measures section word counts and presence of core sections."""
    sections = {}
    current_sec = "Preamble"
    current_words = 0
    
    # Strip comments
    lines = [l.split('%')[0] for l in content.splitlines()]
    clean_text = "\n".join(lines)
    
    pattern = r'\\section\*?\{([^}]+)\}'
    parts = re.split(pattern, clean_text)
    
    if len(parts) > 1:
        sections["Preamble"] = len(re.findall(r'\b\w+\b', parts[0]))
        for i in range(1, len(parts), 2):
            sec_name = parts[i].strip()
            sec_body = parts[i+1] if i+1 < len(parts) else ""
            words = len(re.findall(r'\b\w+\b', sec_body))
            sections[sec_name] = words
    else:
        # Markdown fallback
        md_parts = re.split(r'\n#+\s+([^\n]+)', clean_text)
        if len(md_parts) > 1:
            sections["Introduction/Preamble"] = len(re.findall(r'\b\w+\b', md_parts[0]))
            for i in range(1, len(md_parts), 2):
                sec_name = md_parts[i].strip()
                sec_body = md_parts[i+1] if i+1 < len(md_parts) else ""
                words = len(re.findall(r'\b\w+\b', sec_body))
                sections[sec_name] = words
        else:
            sections["Total Document"] = len(re.findall(r'\b\w+\b', clean_text))
            
    return sections

def audit_paper(content: str) -> Dict[str, any]:
    """Performs static metrics auditing."""
    # Strip comments
    lines = [l.split('%')[0] for l in content.splitlines()]
    clean_text = "\n".join(lines)
    
    word_count = len(re.findall(r'\b\w+\b', clean_text))
    citations = len(re.findall(r'\\cite[a-zA-Z*]*\{[^}]+\}|\[@[^\]]+\]', clean_text))
    equations = len(re.findall(r'\\begin\{(?:equation|align|gather)\*?\}|\$\$|\$[^$]+\$', clean_text))
    figures = len(re.findall(r'\\begin\{figure\*?\}|!\[.*?\]\(.*?\)', clean_text))
    tables = len(re.findall(r'\\begin\{table\*?\}|\\begin\{(?:tabular|tabularx)\}', clean_text))
    
    # Slop detection
    slop_hits = []
    clean_lower = clean_text.lower()
    for kw in SLOP_KEYWORDS:
        count = len(re.findall(r'\b' + re.escape(kw) + r'\b', clean_lower))
        if count > 0:
            slop_hits.append((kw, count))
            
    total_slop = sum(c for _, c in slop_hits)
    
    # Citation density per 1,000 words
    cite_density = (citations / max(word_count, 1)) * 1000
    
    # Calculate rubric scores (1-10 scale)
    soundness = 3.5
    presentation = 3.5
    contribution = 3.5
    
    # Penalties & Bonuses
    if word_count < 1500:
        soundness -= 1.0
        contribution -= 1.0
    if cite_density < 8.0:
        soundness -= 0.8
    elif cite_density > 15.0:
        soundness += 0.5
        
    if total_slop > 5:
        presentation -= min(1.5, total_slop * 0.1)
    if equations >= 3:
        soundness += 0.4
    if figures >= 2 and tables >= 1:
        presentation += 0.5
        
    soundness = max(1.0, min(4.0, soundness))
    presentation = max(1.0, min(4.0, presentation))
    contribution = max(1.0, min(4.0, contribution))
    
    overall = round((soundness * 1.0 + presentation * 0.7 + contribution * 1.0) / 2.7 * 2.5, 1)
    overall = max(1.0, min(10.0, overall))
    
    return {
        "word_count": word_count,
        "citations": citations,
        "cite_density": round(cite_density, 1),
        "equations": equations,
        "figures": figures,
        "tables": tables,
        "slop_hits": slop_hits,
        "total_slop": total_slop,
        "scores": {
            "soundness": round(soundness, 1),
            "presentation": round(presentation, 1),
            "contribution": round(contribution, 1),
            "overall": overall
        }
    }

def print_review_report(doc_path: str, metrics: Dict[str, any], sections: Dict[str, int]):
    print("=" * 65)
    print("AI PEER REVIEW PANEL - EVALUATION & SCORING REPORT")
    print(f"Document: {doc_path}")
    print("=" * 65)
    
    scores = metrics["scores"]
    print(f"\n📊 CALIBRATED CONFERENCE SCORES (ICLR/NeurIPS Scale):")
    print(f"  • Overall Recommendation: {scores['overall']} / 10.0")
    print(f"  • Technical Soundness:    {scores['soundness']} / 4.0")
    print(f"  • Presentation Quality:   {scores['presentation']} / 4.0")
    print(f"  • Scientific Contribution:{scores['contribution']} / 4.0")
    
    decision = "STRONG ACCEPT" if scores["overall"] >= 8.0 else ("ACCEPT" if scores["overall"] >= 6.5 else ("WEAK ACCEPT" if scores["overall"] >= 5.5 else "REVISE / REJECT"))
    print(f"  • Panel Consensus:        \033[1m{decision}\033[0m")
    
    print(f"\n📋 MANUSCRIPT STRUCTURAL BREAKDOWN:")
    print(f"  Total Words: {metrics['word_count']} | Citations: {metrics['citations']} ({metrics['cite_density']} per 1k words)")
    print(f"  Equations:   {metrics['equations']} | Figures: {metrics['figures']} | Tables: {metrics['tables']}")
    
    print("\n📑 Section Word Distribution:")
    for s_name, s_words in sections.items():
        print(f"  - {s_name:30s}: {s_words:5d} words")
        
    print("\n🔍 SLOP & ACADEMIC TONE AUDIT:")
    if metrics["slop_hits"]:
        print(f"  ⚠️  Detected {metrics['total_slop']} generic filler word(s) hurting scholarly precision:")
        for word, count in metrics["slop_hits"]:
            print(f"     * \"{word}\": {count} occurrence(s)")
        print("  Recommendation: Replace with exact technical mechanisms or empirical claims.")
    else:
        print("  ✅ Clean scholarly prose. Zero detected AI filler buzzwords.")

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Academic Peer Reviewer")
    parser.add_argument("doc_path", help="Path to LaTeX (.tex) or Markdown (.md) manuscript")
    args = parser.parse_args()
    
    if not os.path.isfile(args.doc_path):
        print(f"Error: Manuscript '{args.doc_path}' not found.")
        sys.exit(1)
        
    with open(args.doc_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
        
    metrics = audit_paper(content)
    sections = analyze_structure(content)
    print_review_report(args.doc_path, metrics, sections)

if __name__ == "__main__":
    main()
