# Infinity Paper Orchestra

An independently implemented, modular research-to-manuscript workspace. It combines literature discovery, source screening, PDF extraction, multi-role AI drafting, citation checks, figure generation, LaTeX export, and a Streamlit interface plus CLI.

> This is an original implementation by Infinity Tips. It is not Google's PaperOrchestra and does not reuse its source code. Search providers and AI models are optional integrations; configure API keys for live retrieval and model-generated writing.

## Features
- Search OpenAlex, Crossref, and arXiv (network access required).
- Import and extract text from research PDFs.
- Research workflow with distinct planner, literature analyst, section writer, reviewer, and citation-auditor stages.
- Optional OpenAI-compatible model via `OPENAI_API_KEY` and `OPENAI_MODEL`.
- Source-grounded draft structure and bibliography; missing evidence is flagged, not fabricated.
- Generate simple data figures from CSV and export PNG.
- Export Markdown, BibTeX, and a self-contained LaTeX manuscript.
- Streamlit web UI and command-line interface.
- Heuristic manuscript quality report and unit tests.

## Quick start
Python 3.10+ recommended.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env             # add OPENAI_API_KEY for AI writing (optional)
streamlit run app.py
```

CLI:
```bash
python -m paper_orchestra.cli research "Your research question" --out output
python -m paper_orchestra.cli export output/project.json --format latex --out output/paper.tex
```

Without an AI key, the application still searches literature, extracts PDFs, builds a structured evidence brief, exports files, and runs quality checks. AI drafting uses the configured model only when credentials are present.

## Configuration
- `OPENAI_API_KEY`: optional model key.
- `OPENAI_BASE_URL`: optional OpenAI-compatible endpoint.
- `OPENAI_MODEL`: defaults to `gpt-4.1-mini`.
- `MAX_SOURCES`: maximum retrieved records (default 20).

## Responsible research
This tool supports research workflows; it does not establish truth or authorship. Verify every source, quote, statistic, and claim against the original publication. Never submit generated text as a substitute for your own scholarly judgement. Respect publisher terms, copyright, privacy, and institutional policies.

## Project structure
- `paper_orchestra/retrieval.py`: OpenAlex, Crossref, arXiv discovery.
- `paper_orchestra/documents.py`: PDF extraction and source records.
- `paper_orchestra/agents.py`: agent roles and model adapter.
- `paper_orchestra/pipeline.py`: end-to-end workflow.
- `paper_orchestra/exports.py`: Markdown, BibTeX, LaTeX, figures.
- `paper_orchestra/evaluation.py`: heuristic quality checks.
- `app.py`: Streamlit interface.
- `paper_orchestra/cli.py`: CLI.
