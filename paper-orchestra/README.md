# Infinity Paper Orchestra

An independently implemented, modular research-to-manuscript workspace. It combines literature discovery, source screening, PDF extraction, multi-role AI drafting, citation checks, CSV-based figure generation, LaTeX export, and a Streamlit interface plus CLI.

> This is an original implementation by Infinity Tips. It is not Google's PaperOrchestra and does not reuse its source code.

## Features
- Search OpenAlex, Crossref, and arXiv (network access required).
- Import research PDFs and extract selectable text (scanned PDFs need OCR first).
- Planner, literature analyst, writer, reviewer, and citation-auditor stages.
- Optional OpenAI-compatible model via `OPENAI_API_KEY` and `OPENAI_MODEL`.
- Edit drafts, inspect sources, run heuristic checks, and export Markdown, BibTeX, LaTeX, and JSON.
- Generate charts from your own CSV data.
- Streamlit web interface and CLI.

## Setup on macOS
Open Terminal and run:

```bash
cd ~/Downloads
git clone https://github.com/infinitytips1212/website-effects-library.git
cd website-effects-library/paper-orchestra
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
streamlit run app.py
```

If the browser does not open automatically, visit `http://localhost:8501`.

## Enable AI writing (optional)
Add your provider key to `.env` as `OPENAI_API_KEY=your_key_here`, save, and restart Streamlit. Set `OPENAI_MODEL` or `OPENAI_BASE_URL` if required by your provider. API usage may incur charges.

Without an API key, literature search, PDF extraction, evidence inventory, export, CSV charts, and heuristic checks remain available. AI-assisted planning, synthesis, drafting, and review require a configured model key.

## CLI
From this folder with the virtual environment activated:

```bash
python -m paper_orchestra.cli research "Your research question" --out output
python -m paper_orchestra.cli export output/project.json --format latex --out output/paper.tex
python -m paper_orchestra.cli evaluate output/project.json
```

## Important limitations
- Metadata APIs vary in coverage and availability.
- PDF extraction does not OCR scanned pages.
- Citation auditing checks numbering, not whether a reference supports a claim.
- The quality score is heuristic, not peer review, plagiarism detection, or scientific validation.
- Charts use user-supplied CSV data only.
- Verify every claim and reference against original publications before use or submission.
