# LLM Token Price Inflation & Performance Strategy Workspace

Welcome to the LLM Token Price Inflation & Performance Strategy workspace. This repository contains the tools, resources, style guides, and research materials to draft and export premium, operator-grade strategy memos.

Our initial major deliverable is the **LLM Token Price Inflation vs. Performance Improvements Strategy Memo**, a practitioner-level analysis comparing the economic trajectories (input/output pricing) and performance evolutions (LMSYS Chatbot Arena Elo ratings in Text and Coding) of major US and Chinese foundation model families.

---

## Current Research Insights & Progress

Our research folder contains extensive, data-grounded analyses of token pricing and capabilities across multiple generations of US and Chinese large language models. The findings reveal a clear **bifurcation of token economics** and a **rapid performance convergence** at the global frontier:

> **Executive Insight:** The historic "race to the bottom" pricing war has transitioned into highly structured tiering. While high-throughput utility models continue to deflate, elite frontier reasoning models command high premiums due to intensive inference-time compute. Simultaneously, Chinese frontier models (e.g., Qwen 3.7 Max, Kimi K2.6, and DeepSeek V4 Pro) have fully closed the capability gap with US industry leaders (OpenAI, Anthropic, Google DeepMind).

### Frontier Model Economics & Capabilities Matrix

The following matrix synthesizes the live, commercial pricing and LMSYS Arena capabilities of top-tier US and Chinese models as of May 2026:

| Organization | Flagship Model ID | Text Elo | Coding Elo | Commercial Pricing (Input/Output per M) |
| :--- | :--- | :--- | :--- | :--- |
| **Anthropic** | `claude-opus-4-7-thinking` | **1500.25** | **1558.99** | $5.00 / $25.00 |
| **OpenAI** | `gpt-5.5-high` | **1481.32** | **1513.05** | $5.00 / $30.00 |
| **Google** | `gemini-3.1-pro-preview` | **1488.18** | **1524.52** | $2.00 / $12.00 |
| **Alibaba** | `qwen3.7-max-preview` | **1475.21** | **1524.61** | $2.50 / $7.50 |
| **Moonshot** | `kimi-k2.6` | **1462.24** | **1520.58** | $0.95 / $4.00 |
| **DeepSeek** | `deepseek-v4-pro` | **1458.66** | **1503.57** | $0.435 / $0.870 |

### Core Macroeconomic Trends

* **The Bifurcation of US Token Pricing:** High-throughput baseline models have experienced massive deflation (e.g. `gpt-4.1-nano` at $0.10/$0.40, `gemini-2.5-flash-lite` at $0.10/$0.40). However, frontier reasoning models command extreme premiums due to compute overhead, exemplified by `gpt-4.5-preview` at **$75.00/$150.00** and `o1-pro` at **$150.00/$600.00**. Google's Flash line has seen an upward pricing adjustment, with `gemini-3.5-flash` ($1.50/$9.00) reflecting a significant capability upgrade over the 2024 baseline.
* **The Maturity of the Chinese Market:** The "pricing collapse" of early 2024 is over. Elite models like Alibaba's `qwen3.7-max-preview` ($2.50/$7.50) successfully command high commercial rates. Meanwhile, DeepSeek anchors the low-cost baseline, offering `deepseek-v4-pro-thinking` at **$0.435/$0.870**—delivering near-frontier capabilities at a 10-15x discount compared to US peers.
* **Frontier Performance Convergence:** On the LMSYS Arena, the gap between US and Chinese developers has virtually closed. Top models now cluster between **1460–1500 Elo** in general Text capabilities and **1500–1560 Elo** in Coding. Notably, Alibaba's `qwen3.7-max-preview` is the #9 coding model globally, and Moonshot's `kimi-k2.6` holds the #12 spot.

---

## Workspace Structure

The project is organized as follows:

- **`AGENTS.md`**: Central guide and operational checklist for agent systems working in this workspace.
- **`docs/`**: Style guides and structural rules for writing.
  - `writing_style.md`: Defines the authoritative, pragmatic, and analytical tone.
  - `formatting.md`: Details standard markdown elements, heading hierarchy, comparative tables, and prohibited formatting (no standard divider lines, no developer callout alert wrappers).
- **`reference/`**: High-quality reference material.
  - `20260520_FDE_Evolution_Memo_vSHARED.md`: The baseline practitioner-grade FDE memo serving as our target writing style and formatting standard.
- **`inputs/`**: Directory for placing primary customer source materials (PDFs, text, manuals) that form the core data points.
- **`research/`**: Structured research findings, citations, and verbatim source excerpts on US and Chinese token pricing inflation and model performance trajectories.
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
