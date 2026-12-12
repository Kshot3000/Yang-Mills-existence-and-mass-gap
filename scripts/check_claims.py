#!/usr/bin/env python3
"""Honesty guard for this repository.

The Yang-Mills mass gap is an open problem. This repo exists to attack it,
not to announce it. This script fails if the documentation drifts into a
solution claim that is not backed by a checked evidence file, or if the
up-front honest status disappears from the README.

Rules
-----
1. Required files exist: README.md, docs/PROBLEM.md,
   docs/STATE-OF-PLAY.md, docs/ATTACK-PLAN.md.
2. README.md states the honest status: the Clay problem is unsolved and
   the mass gap is open (both phrases, case-insensitive).
3. No Markdown file makes an unqualified solution claim (patterns below)
   unless evidence/SOLUTION.md exists AND records, at minimum, a formal
   statement, a kernel/build check, an axiom audit, and independent
   review. Lines that negate the claim ("not solved", "no proof",
   "remains open", ...) or that quote the mission ("solve it") are not
   claims and are skipped.
4. Every file in docs/ cites at least one http(s) source URL, so a doc
   cannot quietly become unsourced assertion.

Usage:  python3 scripts/check_claims.py [--self-test] [repo_root]
Exit 0 = clean, 1 = violations printed, 2 = usage/setup error.
"""

from __future__ import annotations

import re
import sys
import tempfile
from pathlib import Path

REQUIRED = [
    "README.md",
    "docs/PROBLEM.md",
    "docs/STATE-OF-PLAY.md",
    "docs/ATTACK-PLAN.md",
]

# Unqualified solution claims. Deliberately narrow: this guards against
# announcement drift, not against discussing other people's claims
# (which must still be labelled in prose -- review catches that).
CLAIM_PATTERNS = [
    r"\bwe\s+(?:have\s+)?(?:solved|proved|proven)\b",
    r"\bthis\s+(?:repo|repository|project|paper|work)\s+(?:solves|proves|solved|proved)\b",
    r"\bmass\s+gap\s+(?:is|has\s+been)\s+(?:now\s+)?(?:proven|proved|solved|established)\b",
    r"\bproblem\s+(?:is|has\s+been)\s+(?:now\s+)?solved\b",
    r"\bproof\s+is\s+complete\b",
    r"\bq\.?e\.?d\.?\b.*\bmass\s+gap\b",
]

# A line carrying one of these is denying/qualifying, not claiming.
NEGATIONS = [
    "not ", "no ", "never", "nobody", "no one", "remains open",
    "still open", "unsolved", "unproven", "without", "unless",
    "would", "if ", "until", "claim", "alleged", "reported",
]

EVIDENCE_REQUIREMENTS = [
    "formal statement",
    "axiom",
    "independent",
]


def check(root: Path) -> list[str]:
    problems: list[str] = []

    for rel in REQUIRED:
        if not (root / rel).is_file():
            problems.append(f"missing required file: {rel}")
    if problems:
        return problems

    readme = (root / "README.md").read_text(encoding="utf-8").lower()
    if "unsolved" not in readme:
        problems.append("README.md no longer states the problem is unsolved")
    if not re.search(r"mass\s+gap[^.]{0,60}\bopen\b|\bopen\b[^.]{0,60}mass\s+gap", readme):
        problems.append("README.md no longer states the mass gap is open")

    evidence = root / "evidence" / "SOLUTION.md"
    evidence_ok = False
    if evidence.is_file():
        text = evidence.read_text(encoding="utf-8").lower()
        missing = [r for r in EVIDENCE_REQUIREMENTS if r not in text]
        has_check = "kernel" in text or "build" in text
        if missing or not has_check:
            problems.append(
                "evidence/SOLUTION.md exists but is incomplete "
                f"(missing: {missing or 'kernel/build check'})"
            )
        else:
            evidence_ok = True

    compiled = [re.compile(p, re.IGNORECASE) for p in CLAIM_PATTERNS]
    md_files = sorted(
        p for p in root.rglob("*.md")
        if ".git" not in p.parts
    )
    for path in md_files:
        rel = path.relative_to(root).as_posix()
        for lineno, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            low = line.lower()
            if any(neg in low for neg in NEGATIONS):
                continue
            for pat in compiled:
                if pat.search(line) and not evidence_ok:
                    problems.append(
                        f"{rel}:{lineno}: unqualified solution claim "
                        f"without checked evidence/SOLUTION.md: {line.strip()!r}"
                    )

    for path in sorted((root / "docs").glob("*.md")):
        if not re.search(r"https?://\S+", path.read_text(encoding="utf-8")):
            problems.append(f"docs/{path.name}: no source URL cited")

    return problems


def self_test() -> int:
    """Prove the guard both passes a clean tree and catches a claim."""
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "docs").mkdir()
        (root / "README.md").write_text(
            "Clay lists this unsolved. The mass gap is open. Solve it.\n",
            encoding="utf-8",
        )
        for name in ("PROBLEM.md", "STATE-OF-PLAY.md", "ATTACK-PLAN.md"):
            (root / "docs" / name).write_text(
                "Source: https://example.org/ -- the gap remains open, "
                "not solved.\n",
                encoding="utf-8",
            )
        clean = check(root)
        if clean:
            failures += 1
            print(f"SELF-TEST FAIL: clean tree flagged: {clean}")
        else:
            print("self-test: clean tree passes")

        (root / "docs" / "ATTACK-PLAN.md").write_text(
            "Source: https://example.org/\nWe have solved the mass gap.\n",
            encoding="utf-8",
        )
        dirty = check(root)
        if any("unqualified solution claim" in p for p in dirty):
            print("self-test: unbacked solution claim caught")
        else:
            failures += 1
            print(f"SELF-TEST FAIL: claim not caught: {dirty}")

        (root / "docs" / "ATTACK-PLAN.md").write_text(
            "No sources here.\n", encoding="utf-8"
        )
        unsourced = check(root)
        if any("no source URL" in p for p in unsourced):
            print("self-test: unsourced doc caught")
        else:
            failures += 1
            print(f"SELF-TEST FAIL: unsourced doc not caught: {unsourced}")
    return failures


def main(argv: list[str]) -> int:
    args = [a for a in argv[1:] if a != "--self-test"]
    if "--self-test" in argv[1:]:
        bad = self_test()
        if bad:
            print(f"check_claims self-test: {bad} failure(s)")
            return 1
        print("check_claims self-test: all passed")
        if not args:
            return 0
    root = Path(args[0]).resolve() if args else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"not a directory: {root}")
        return 2
    problems = check(root)
    if problems:
        for p in problems:
            print(f"FAIL: {p}")
        print(f"check_claims: {len(problems)} violation(s)")
        return 1
    md = [p for p in root.rglob("*.md") if ".git" not in p.parts]
    print(f"check_claims: clean ({len(md)} markdown files checked)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
