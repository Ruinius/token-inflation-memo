# AI Forward Deployed Engineering (FDE) Strategy Memo Workspace

Welcome to the AI FDE Strategy Memo workspace. This repository contains the tools, resources, style guides, and research materials to draft and export premium, operator-grade strategy memos.

Our initial major deliverable is **The Evolution of AI Forward Deployed Engineering (FDE)**, a practitioner-level analysis of the deployment models of Palantir, C3 AI, OpenAI, Anthropic, and Google Cloud, detailing the structures of modern FDE pods and the commercial/economic realities of scaling customer-embedded AI engineering.

---

## Workspace Structure

The project is organized as follows:

- **`AGENTS.md`**: Central guide and operational checklist for agent systems working in this workspace.
- **`docs/`**: Style guides and structural rules for writing.
  - `writing_style.md`: Defines the authoritative, pragmatic, and analytical tone.
  - `formatting.md`: Details standard markdown elements, heading hierarchy, comparative tables, and prohibited formatting (no standard divider lines, no developer callout alert wrappers).
- **`reference/`**: High-quality reference material.
  - `20260520_FDE_Evolution_Memo_vSHARED.md`: The baseline practitioner-grade memo serving as our gold standard.
- **`inputs/`**: Directory for placing primary customer source materials (PDFs, text, manuals) that form the core data points.
- **`research/`**: Structured research findings, citations, and verbatim source excerpts.
- **`skills/`**: Customized workflows and scripts for document generation.
  - `skills/research_memo/SKILL.md`: Detailed step-by-step workflow for the research memo creation.
  - `skills/scripts/`: Automation scripts to convert markdown to PDF and DOCX formats (`export_pdf.py` and `export_docx.py`) and extract texts (`read_pdf.py` and `read_docx.py`).
- **`output/`**: Directory containing generated document outlines, draft memos, and final compiled assets.

---

## Setup & Getting Started

This repository uses the modern `uv` Python package manager for reliable, fast environment management.

### Prerequisites

Ensure you have `uv` installed. If you do not have it:
- On Windows (PowerShell):
  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

### Initialize the Environment

1. Clone or navigate to the workspace directory.
2. Initialize the virtual environment:
   ```powershell
   uv venv
   ```
3. Install the required dependencies:
   ```powershell
   uv add markdown xhtml2pdf python-docx pypdf
   ```

### Running Utility Scripts

All tools must be executed using `uv run`. For example:

- **Exporting a markdown memo to DOCX and PDF formats**:
  ```powershell
  uv run python skills/scripts/export_docx.py output/memo.md
  uv run python skills/scripts/export_pdf.py output/memo.md
  ```

- **Reading/extracting text from a PDF**:
  ```powershell
  uv run python skills/scripts/read_pdf.py inputs/input_document.pdf output/extracted_text.txt
  ```

- **Reading/extracting text from a Word document (DOCX)**:
  ```powershell
  uv run python skills/scripts/read_docx.py inputs/input_document.docx output/extracted_text.txt
  ```

---

## Writing & Formatting Guidelines

All drafts generated in this workspace must align with the parameters defined in `docs/writing_style.md` and `docs/formatting.md`. 

Key rules:
- **Tone**: Professional, fact-driven, decisive, and humble but expert.
- **Tables**: Column headers left-aligned (`:---`), row labels bolded.
- **Profiles**: Introduced by H3 headers, followed immediately by a single-paragraph blockquote (`>`) outlining the profile definition.
- **Prohibited Formatting**:
  - No horizontal separator lines (`---`).
  - No developer alert block wrappers (e.g. `[!IMPORTANT]`, `[!NOTE]`).
  - No placeholders or unverified stats.
