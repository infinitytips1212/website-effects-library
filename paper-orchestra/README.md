# Infinity Paper Orchestra

An independently implemented, modular research-to-manuscript workspace. It combines literature discovery, source screening, PDF extraction, multi-role AI drafting, citation checks, figure generation, LaTeX export, and a Streamlit interface plus CLI.

> This is an original implementation by Infinity Tips. It is not Google's PaperOrchestra and does not reuse its source code. Search providers and AI models are optional integrations; configure API keys for live retrieval and model-generated writing.

## Features
- Search OpenAlex, Crossref, and arXiv (network access required).
- Import and extract text from research PDFs.
- Research workflow with distinct planner, literature analyst, section writer, reviewer, and citation-auditor stages.
- Optional OpenAI-compatible model via `OPENAI_API_KEY` and `OPENAI_MODEL`.
- Source-grounded draft structure and bibliography; missing evidence is flagged, not fabricated.
- Export Markdown, BibTeX, and a LaTeX manuscript.
- Streamlit web UI and command-line interface.
- Heuristic manuscript quality report and unit tests.

## Setup on macOS
Open Terminal, then run these commands one by one:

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

Your browser will open the app. If it does not, copy the local address printed in Terminal (usually `http://localhost:8501`) into your browser.

## Enable AI writing (optional)
1. Open the `.env` file inside the `paper-orchestra` folder.
2. Add your model provider's API key after `OPENAI_API_KEY=`.
3. Optionally set `OPENAI_MODEL` and `OPENAI_BASE_URL` for a compatible provider.
4. Save the file and restart Streamlit.

Without an API key, literature search, PDF extraction, evidence inventory, exports, and quality checks remain available. AI-generated planning, synthesis, drafting, and review require a configured model key. API usage may incur charges from your provider.

## CLI
Run these commands from inside the `paper-orchestra` folder with the virtual environment activated:

```bash
python -m paper_orchestra.cli research "Your research question" --out output
python -m paper_orchestra.cli export output/project.json --format latex --out output/paper.tex
python -m paper_orchestra.cli evaluate output/project.json
```

## Important limitations
- Literature search uses public metadata APIs; provider coverage and availability vary.
- PDF text extraction does not perform OCR on scanned pages.
- Citation auditing checks citation-number structure, not whether a source actually supports a claim.
- Quality scoring is heuristic and is not peer review, plagiarism detection, or proof of scientific validity.
- LaTeX export is a starting point; review bibliography style and target-venue formatting.
- Verify every source, quote, statistic, method, and claim against the original publication before relying on or submitting output.

## Configuration
- `OPENAI_API_KEY`: optional model key.
- `OPENAI_BASE_URL`: optional OpenAI-compatible endpoint.
- `OPENAI_MODEL`: defaults to `gpt-4.1-mini`.
- `MAX_SOURCES`: default 20.
