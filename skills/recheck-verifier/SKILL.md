---
name: recheck-verifier
description: Verifier. After the fixer works, checks in the new PDF whether each earlier finding is fixed, still present or partly fixed, and what new problems appeared.
---

# Recheck Verifier

**Role in the team:** closes the detector-fixer loop. Run 05 in `prompts/review/05-recheck.md`.

## Steps
1. Read the earlier detector reports in `work/review/`.
2. Pages move after fixes, so find each finding in the **new** PDF by its content, not its page number.
3. For each finding, give a status: fixed, still present, or partly fixed. Back it with a page image.
4. List new problems the fixes created.

## Output
`work/review/NN-recheck.md`:
- first line: verdict;
- a table: finding, status, evidence;
- a list of new findings.

## Rules
- Do not edit project files. Do not trust the fixer's own claim that something is fixed.
