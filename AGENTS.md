# Antigravity Agent Guidelines & Project Index

Welcome, Agent. This repository is dedicated to the research, compilation, and production of premium, operator-grade enterprise strategy memos. Currently, our primary focus is the **LLM Token Price Inflation vs. Performance Improvements Strategy Memo**.

---

## 1. Project Directory Structure

Below is the complete file structure of this repository with a brief description of each folder and key file:

```text
token-inflation-memo/
├── AGENTS.md                          # [THIS FILE] Central agent guide, architectural patterns, and project index
├── LICENSE                            # Software license agreement
├── docs/                              # Project documentation and style guides
│   ├── formatting.md                  # Strict markdown, heading, blockquote, and typography standards
│   └── writing_style.md               # Analytical, authoritative tone, voice, and structural guidelines
├── inputs/                            # Primary customer-provided source files (PDFs, text, manuals)
│   └── .gitkeep                       # Keep directory structure in Git
├── reference/                         # Shared reference documents and gold standard memos
│   └── 20260520_FDE_Evolution_Memo_vSHARED.md # Baseline reference memo representing the target writing style and formatting standard
├── research/                          # Source-level research documents, verbatim quotes, and notes
│   ├── china_performance_improvements.md # Research findings on China model performance improvements
│   ├── china_token_price_inflation.md # Research findings on China token pricing dynamics
│   ├── us_performance_improvements.md # Research findings on US model performance improvements
│   └── us_token_price_inflation.md    # Research findings on US token pricing dynamics
├── skills/                            # Specialized custom workflows and tool definitions
│   ├── research_memo/
│   │   └── SKILL.md                   # Detailed custom skill blueprint for memo creation
│   └── scripts/                       # Python scripts for file parsing and conversion
│       ├── export_docx.py             # Export markdown memos to beautiful DOCX files
│       ├── export_pdf.py              # Export markdown memos to beautiful PDF files (using xhtml2pdf)
│       ├── read_docx.py               # Extract text from DOCX files
│       └── read_pdf.py                # Extract text from PDF files (using pypdf)
└── output/                            # Output directory for outlines, drafts, and finalized memos
```

---

## 2. Agent Operational Checklist

Whenever you are working on tasks within this repository, follow these precise guidelines:

### Pre-Coding & Setup Check
1. **Always read `AGENTS.md`** before writing code or implementing new features.
2. Ensure the Python environment is initialized using `uv venv`.
3. Ensure all Python dependencies (`markdown`, `xhtml2pdf`, `python-docx`, `pypdf`) are properly added via `uv add <dependency>`.
4. Run all Python scripts exclusively using `uv run python <script_path>`.

### Research & Drafting Workflow (Research Memo Skill)
If your task is to research and draft a memo, adhere strictly to the workflow specified in `skills/research_memo/SKILL.md`:
1. **Style Synthesis**: Check `docs/writing_style.md` and `docs/formatting.md`. Align tone and formatting to match `reference/20260520_FDE_Evolution_Memo_vSHARED.md`.
2. **Collect Topics**: Ask the user for specific research areas or target companies.
3. **Primary Inputs**: Scan `inputs/` and extract critical facts using `read_docx.py`/`read_pdf.py` or standard reads.
4. **Target Research**: Execute web/API research, writing findings to `research/<source>.md` with short summaries and raw verbatim excerpts.
5. **Outline Alignment**: Propose/confirm an outline in `output/outline.md` and get user approval before writing.
6. **Drafting**: Create the draft in `output/` (e.g. `output/LLM_Token_Inflation_Memo_Draft.md`).
    - **CRITICAL FORMATTING RULE**: Strictly avoid standard dividers (`---`) or GitHub-style alerts (`[!IMPORTANT]`, `[!NOTE]`, etc.) in final drafts. Use simple blockquotes (`>`) to emphasize profiles or key statements, and styled tables for comparisons.
7. **Exporting**: Convert the markdown draft using `uv run python skills/scripts/export_docx.py` and `uv run python skills/scripts/export_pdf.py`. Never overwrite style reference memos.

---

## 3. Environment & Compatibility Requirements

- **Operating System**: Windows
- **Terminal Shell**: PowerShell (`pwsh`)
- **Python Package Manager**: `uv` (Never use `pip` or `venv` directly)
- **Virtual Environment location**: `.venv/` (relative to project root)
- **Temporary Code**: All temporary scripts and scratch logs must be written to `tmp/` (e.g. `tmp/scratch.py`), never to user homes or project root folders.
- **Server Execution**: Never spin up background servers on your own. Explicitly ask the user to start servers if required.
