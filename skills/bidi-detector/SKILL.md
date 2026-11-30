---
name: bidi-detector
description: Detector. Audits a compiled Hebrew/English LaTeX PDF for direction errors (reversed Hebrew, English, numbers, parentheses, TOC numbering). Use after every build; reports only, never edits.
---

# BiDi Detector

**Role in the team:** detector, run 01 in `prompts/review/01-bidi.md`. It finds; the `fixer` repairs.

## Input
- The compiled PDF (`report.pdf`) and the sources (`main.tex`, `my-template.cls`, `chapters/`, `figures/`).

## Steps
1. Extract text page by page (`pdftotext -layout -f N -l N`). Flag candidates:
   - a Hebrew word that starts with a final letter (ך ם ן ף ץ), which means reversed Hebrew;
   - reversed English words or acronyms;
   - split or reversed numbers: decimals, ranges, percentages, currency, dates, versions;
   - reversed section numbers in the table of contents (1.2 instead of 2.1).
2. pdftotext scrambles RTL text itself, so confirm every candidate **visually**: `pdftoppm -r 70 -png` and look at the page.
3. Look at each page for things text extraction cannot show:
   - mirrored parentheses;
   - table cells that start with an English word or a number and flip the cell;
   - labels inside TikZ diagrams.

## Output
`work/review/NN-bidi-audit.md`:
- first line: verdict and number of findings;
- then one row per finding: printed page and PDF page, the exact text, the rule it breaks, severity.

## Rules
- Do not edit project files. Do not fix.
- Prefer root causes. "Every table cell that starts with `\num` flips" is one finding with many places, not 20 findings.
