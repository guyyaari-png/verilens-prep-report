#!/bin/bash
# build.sh — גרפי הנתונים ב-Python, ואז ארבע הרצות: lualatex, biber, lualatex, lualatex
set -e
cd "$(dirname "$0")"
if command -v python3 >/dev/null; then python3 figures/python/make_figures.py; fi
lualatex -interaction=nonstopmode -jobname=report main.tex >/dev/null || true
biber report >/dev/null
lualatex -interaction=nonstopmode -jobname=report main.tex >/dev/null || true
lualatex -interaction=nonstopmode -jobname=report main.tex >/dev/null || true
grep -E "^!|Output written" report.log || true
