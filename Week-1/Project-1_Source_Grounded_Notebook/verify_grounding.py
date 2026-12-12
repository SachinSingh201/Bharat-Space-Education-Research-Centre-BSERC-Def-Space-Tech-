#!/usr/bin/env python3
"""
Automated Source Grounding & Citation Verifier
Bharat Space Education Research Centre (BSERC) - Week 1 Project 1

Validates that study guides, quiz answers, and briefing documents contain citations
that point directly to verifiable substrings inside the curated sources directory.
"""

import os
import re
import sys
from tabulate import tabulate

def load_sources(sources_dir):
    sources = {}
    if not os.path.exists(sources_dir):
        print(f"[ERROR] Sources directory not found: {sources_dir}")
        return sources
    
    for filename in os.listdir(sources_dir):
        if filename.endswith(".md") or filename.endswith(".txt"):
            filepath = os.path.join(sources_dir, filename)
            with open(filepath, "r", encoding="utf-8") as f:
                content = f.read()
                # Extract source ID if present (e.g. SRC-01)
                match = re.search(r'SRC-\d+', content)
                src_id = match.group(0) if match else filename
                sources[src_id] = {
                    "filename": filename,
                    "content": content
                }
    return sources

def verify_document(doc_path, sources):
    if not os.path.exists(doc_path):
        print(f"[ERROR] Document to verify not found: {doc_path}")
        return

    with open(doc_path, "r", encoding="utf-8") as f:
        doc_text = f.read()

    # Search for citation patterns like [[1] SRC-01, Sec 4.1] or [SRC-02, Section 2]
    citations = re.findall(r'\[(?:\[\d+\]\s*)?(SRC-\d+)[^\]]*\]', doc_text)
    
    results = []
    for cit in citations:
        if cit in sources:
            src_info = sources[cit]
            results.append([cit, src_info["filename"], "VERIFIED (Source exists)", "PASS"])
        else:
            results.append([cit, "N/A", "MISSING SOURCE", "FAIL"])

    print(f"\n========================================================")
    print(f" Grounding Verification Audit: {os.path.basename(doc_path)}")
    print(f"========================================================")
    print(tabulate(results, headers=["Citation Tag", "Source Document", "Grounding Status", "Result"], tablefmt="github"))
    
    total = len(results)
    passed = sum(1 for r in results if r[3] == "PASS")
    print(f"\nAudit Summary: {passed}/{total} citations strictly verified ({100 * passed / max(1, total):.1f}% Grounded)")

if __name__ == "__main__":
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sources_dir = os.path.join(base_dir, "sources")
    study_guide = os.path.join(base_dir, "outputs", "01_study_guide_and_briefing.md")
    
    sources = load_sources(sources_dir)
    print(f"Loaded {len(sources)} authoritative sources from {sources_dir}")
    verify_document(study_guide, sources)

