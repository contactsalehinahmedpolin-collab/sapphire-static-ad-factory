#!/usr/bin/env python3
"""
Sapphire Static Ad Factory — Supplement & DTC Headline Compliance Gate
Audits static ad copy batches (JSON/CSV/text) for Meta/Google policy compliance
and Profit-Per-Order direct-response hygiene before rendering creative batches.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

POLICY_RULES = [
    (re.compile(r"\b(cure|cures|cured|treat|treats|heal|heals|prevent|prevents)\b", re.I), "Disallowed medical/disease claim — rewrite using 'helps support'."),
    (re.compile(r"\b(guaranteed?|100%\s+results|instant\s+fix|miracle)\b", re.I), "Disallowed exaggerated guarantee claim."),
    (re.compile(r"\b(before\s+and\s+after|lose\s+\d+\s+lbs)\b", re.I), "High-risk Meta body-claim rejection pattern."),
    (re.compile(r"!!!"), "Excessive punctuation lowers ad quality score."),
]


def check_headline(headline: str, max_chars: int = 65) -> dict:
    issues = []
    for pat, msg in POLICY_RULES:
        m = pat.search(headline)
        if m:
            issues.append(f"{m.group(0)}: {msg}")
    if len(headline.strip()) > max_chars:
        issues.append(f"Too long ({len(headline.strip())} chars > {max_chars} char mobile fold limit).")
    return {"headline": headline, "passed": len(issues) == 0, "issues": issues}


def main():
    p = argparse.ArgumentParser(description="Validate static ad headlines before batch generation.")
    p.add_argument("headlines", nargs="*", help="Headlines to check")
    p.add_argument("--file", type=Path, help="Text file with one headline per line")
    p.add_argument("--max-chars", type=int, default=65)
    args = p.parse_args()

    items = list(args.headlines)
    if args.file:
        items.extend([ln.strip() for ln in args.file.read_text(encoding="utf-8").splitlines() if ln.strip()])
    if not items:
        print("Provide headlines or --file", file=sys.stderr)
        sys.exit(2)

    results = [check_headline(h, args.max_chars) for h in items]
    print(json.dumps({"all_passed": all(r["passed"] for r in results), "results": results}, indent=2))
    sys.exit(0 if all(r["passed"] for r in results) else 1)


if __name__ == "__main__":
    main()
