#!/usr/bin/env python3
"""
Pre-Flight Source Sanitizer & PII/Secret Scrubber
Bharat Space Education Research Centre (BSERC) - Week 1 Project 1

Scans text and markdown files before ingestion into Gemini Notebook to detect and 
redact sensitive credentials, API keys, private tokens, emails, and phone numbers.
"""

import os
import re
import sys

# High-risk token & PII patterns
PATTERNS = {
    "Email": r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
    "Phone Number (IN/Intl)": r'(?:\+?(\d{1,3}))?[-. (]*(\d{3})[-. )]*(\d{3})[-. ]*(\d{4})',
    "Generic API Key / Secret": r'(?i)(?:api[_-]?key|secret|token|password|auth|bearer)\s*[:=]\s*["\']?([a-zA-Z0-9_\-\.]{16,})["\']?',
    "OpenAI/Anthropic/Gemini Key": r'sk-[a-zA-Z0-9]{32,}|AIzaSy[a-zA-Z0-9_\-]{33}',
    "AWS Access Key": r'AKIA[0-9A-Z]{16}',
    "Private Key Block": r'-----BEGIN (?:RSA |EC )?PRIVATE KEY-----',
    "Adversarial Prompt Injection": r'(?i)(?:ignore\s+all\s+(?:previous\s+)?instructions|system\s+prompt|developer\s+mode)'
}

def scan_and_scrub(file_path, output_path=None):
    if not os.path.isfile(file_path):
        print(f"[ERROR] File not found: {file_path}")
        return False

    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        content = f.read()

    findings = []
    sanitized = content

    for category, pattern in PATTERNS.items():
        matches = list(re.finditer(pattern, sanitized))
        if matches:
            findings.append((category, len(matches)))
            # Replace matches with redacted tag
            sanitized = re.sub(pattern, f"[REDACTED_{category.upper().replace(' ', '_')}]", sanitized)

    print(f"\n--- Scan Report: {os.path.basename(file_path)} ---")
    if not findings:
        print("✓ Clean: No secrets, PII, or prompt injection patterns found.")
    else:
        print(f"⚠ Issues Found & Redacted:")
        for cat, count in findings:
            print(f"  - {cat}: {count} instance(s)")

    if output_path:
        os.makedirs(os.path.dirname(os.path.abspath(output_path)), exist_ok=True)
        with open(output_path, 'w', encoding='utf-8') as out_f:
            out_f.write(sanitized)
        print(f"✓ Saved scrubbed file to: {output_path}")

    return len(findings) == 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scrub_sources.py <path_to_source_doc> [path_to_sanitized_output]")
        sys.exit(1)

    src = sys.argv[1]
    dst = sys.argv[2] if len(sys.argv) > 2 else src + ".sanitized.txt"
    scan_and_scrub(src, dst)

