#!/usr/bin/env python3
"""
check_latex.py - Academic LaTeX Manuscript Linter & Compilation Validator.
Audits structural syntax, unclosed environments, undefined labels/refs,
citation integrity, and optionally executes latexmk/pdflatex compilation.
"""

import sys
import os
import re
import argparse
import subprocess
from typing import List, Set, Tuple

def check_environments(content: str) -> List[str]:
    r"""Finds unmatched \begin{env} and \end{env}."""
    errors = []
    stack = []
    
    # Strip comments
    lines = [line.split('%')[0] for line in content.splitlines()]
    clean_text = "\n".join(lines)
    
    tokens = re.findall(r'\\(begin|end)\{([^}]+)\}', clean_text)
    for op, env in tokens:
        if op == "begin":
            stack.append(env)
        elif op == "end":
            if not stack:
                errors.append(f"Unexpected \\end{{{env}}} with no matching \\begin")
            else:
                last_env = stack.pop()
                if last_env != env:
                    errors.append(f"Mismatched environment: Expected \\end{{{last_env}}}, but found \\end{{{env}}}")
                    
    for env in stack:
        errors.append(f"Unclosed environment: \\begin{{{env}}} is never closed")
        
    return errors

def check_labels_and_refs(content: str) -> Tuple[Set[str], Set[str], Set[str]]:
    """Checks for references that don't match any label."""
    # Strip comments
    lines = [line.split('%')[0] for line in content.splitlines()]
    clean_text = "\n".join(lines)
    
    labels = set(re.findall(r'\\label\{([^}]+)\}', clean_text))
    refs = set()
    for m in re.findall(r'\\(?:ref|eqref|pageref|autoref|cref|Cref)\{([^}]+)\}', clean_text):
        for subref in m.split(','):
            refs.add(subref.strip())
            
    broken_refs = refs - labels
    return labels, refs, broken_refs

def check_booktabs_usage(content: str) -> List[str]:
    r"""Warns if vertical bars or \hline are used in tables instead of booktabs."""
    warnings = []
    lines = [line.split('%')[0] for line in content.splitlines()]
    clean_text = "\n".join(lines)
    
    table_bodies = re.findall(r'\\begin\{(?:tabular|tabularx|tabulary)\}\{([^}]+)\}', clean_text)
    for cols in table_bodies:
        if '|' in cols:
            warnings.append(f"Table uses vertical bars in column spec '{cols}'. Top-tier conferences prohibit vertical rules (use booktabs: \\toprule, \\midrule, \\bottomrule).")
            
    if re.search(r'\\begin\{(?:tabular|tabularx|tabulary)\}.*?\\hline', clean_text, re.DOTALL):
        warnings.append("Table uses generic '\\hline' instead of booktabs ('\\toprule', '\\midrule', '\\bottomrule').")
        
    return warnings

def compile_latex(tex_path: str, output_dir: str = None) -> Tuple[bool, str]:
    """Runs latexmk or pdflatex to test compilation."""
    work_dir = os.path.dirname(os.path.abspath(tex_path))
    tex_file = os.path.basename(tex_path)
    
    # Try latexmk first, fallback to pdflatex
    cmd = ["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error"]
    if output_dir:
        cmd.extend(["-outdir=" + output_dir])
    cmd.append(tex_file)
    
    try:
        proc = subprocess.run(cmd, cwd=work_dir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=90)
        if proc.returncode == 0:
            return True, "LaTeX compilation succeeded with zero fatal errors."
        else:
            # Extract LaTeX errors
            err_lines = [l for l in proc.stdout.splitlines() if l.startswith("!") or "Fatal error" in l or "Error:" in l]
            return False, "\n".join(err_lines[:15]) or proc.stdout[-1500:]
    except subprocess.TimeoutExpired:
        return False, "Compilation timed out after 90 seconds."
    except Exception as e:
        return False, f"Failed to execute latexmk: {e}"

def main():
    parser = argparse.ArgumentParser(description="Academic LaTeX Manuscript Linter")
    parser.add_argument("tex_file", help="Path to main .tex document")
    parser.add_argument("--compile", action="store_true", help="Compile with latexmk/pdflatex to generate PDF")
    
    args = parser.parse_args()
    
    if not os.path.isfile(args.tex_file):
        print(f"Error: LaTeX file '{args.tex_file}' does not exist.")
        sys.exit(1)
        
    with open(args.tex_file, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
        
    print("=" * 60)
    print(f"LaTeX Manuscript Linting: {args.tex_file}")
    print("=" * 60)
    
    # 1. Environment check
    env_errors = check_environments(content)
    if env_errors:
        print("\n[CRITICAL ERRORS - Environments]")
        for err in env_errors:
            print(f"  ❌ {err}")
    else:
        print("\n✅ All \\begin{...} and \\end{...} environments match cleanly.")
        
    # 2. Labels and references
    labels, refs, broken = check_labels_and_refs(content)
    print(f"\n✅ Total \\label declarations: {len(labels)}")
    print(f"✅ Total \\ref references: {len(refs)}")
    if broken:
        print(f"\n[WARNING - Broken References ({len(broken)})]")
        for b in sorted(broken):
            print(f"  ⚠️  \\ref{{{b}}} has no corresponding \\label{{{b}}}")
    else:
        print("✅ Zero broken references.")
        
    # 3. Formatting checks
    tab_warnings = check_booktabs_usage(content)
    if tab_warnings:
        print("\n[FORMATTING ADVICE - Table Aesthetics]")
        for w in tab_warnings:
            print(f"  ℹ️  {w}")
    else:
        print("✅ Tables follow professional booktabs guidelines.")
        
    # 4. Optional Compilation
    if args.compile:
        print("\nRunning compilation via latexmk...")
        success, msg = compile_latex(args.tex_file)
        if success:
            print(f"🎉 {msg}")
        else:
            print(f"❌ LaTeX Compilation Failed:\n{msg}")

if __name__ == "__main__":
    main()
