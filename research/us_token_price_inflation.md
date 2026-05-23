# US Token Price Inflation Analysis

**Source Citations:**
- **Arena Database:** [LMSYS Arena Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **OpenRouter API:** [OpenRouter API Model Directory (https://openrouter.ai/api/v1/models)](https://openrouter.ai/api/v1/models)
- **Extracted Date:** May 2026 (Live data)

## Short Summary
This document provides a highly structured analysis of token pricing across successive generations of the three dominant US model families: OpenAI (ChatGPT/GPT series), Anthropic (Claude), and Google (Gemini). It reveals a clear "bifurcation of token economics" in 2025–2026: while baseline, high-throughput models (e.g., GPT-4.1-nano, Gemini 2.0/2.5 Flash Lite) continued to experience price deflation, advanced reasoning-intensive and premier frontier models (e.g., GPT-4.5 Preview at $75/$150, Gemini 3.5 Flash at $1.5/$9, and advanced thinking tiers) introduced substantial price inflation due to high compute/reasoning overhead.

## Raw Relevant Excerpts & Data Tables

### 1. OpenAI (ChatGPT / GPT / o1/o3 Series) Token Pricing
OpenAI's pricing trajectory shows a massive 2024 decline from GPT-4 ($30/$60) down to GPT-4o mini ($0.15/$0.60), followed by two inflationary vectors in 2025-2026:
1. **The Reasoning Premium:** `o1-2024-12-17` at $15/$60 and the premium `gpt-4.5-preview-2025-02-27` at $75/$150 represent a massive markup for deep thinking capabilities. The elite `o1-pro` tier at $150/$600 represents the extreme upper bound of reasoning costs.
2. **Next-Gen Tiering:** The GPT-5.x line introduces structured scaling (Nano/Mini/Base/High) with higher output costs ($10-$14/M) reflecting larger agentic execution budgets.

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `gpt-3.5-turbo-0125` | $0.5000/M | $1.5000/M | 16,385 | Arena |
| `gpt-3.5-turbo-1106` | $1.0000/M | $2.0000/M | 16,385 | Arena |
| `chatgpt-4o-latest-20250326` | $5.0000/M | $15.0000/M | 128,000 | Arena |
| `gpt-4-0125-preview` | $10.0000/M | $30.0000/M | 128,000 | Arena |
| `gpt-4-0314` | $30.0000/M | $60.0000/M | 8,191 | Arena |
| `gpt-4-0613` | $30.0000/M | $60.0000/M | 8,192 | Arena |
| `gpt-4-1106-preview` | $10.0000/M | $30.0000/M | 128,000 | Arena |
| `gpt-4-turbo-2024-04-09` | $10.0000/M | $30.0000/M | 128,000 | Arena |
| `gpt-4.5-preview-2025-02-27` | $75.0000/M | $150.0000/M | 128,000 | Arena |
| `gpt-4o-2024-05-13` | $5.0000/M | $15.0000/M | 128,000 | Arena |
| `gpt-4o-2024-08-06` | $2.5000/M | $10.0000/M | 128,000 | Arena |
| `gpt-4o-mini-2024-07-18` | $0.1500/M | $0.6000/M | 128,000 | Arena |
| `o1-2024-12-17` | $15.0000/M | $60.0000/M | 200,000 | Arena |
| `o1-mini` | $1.1000/M | $4.4000/M | N/A | Arena |
| `o1-preview` | $15.0000/M | $60.0000/M | N/A | Arena |
| `o1-pro` | $150.0000/M | $600.0000/M | 200,000 | OpenRouter (openai/o1-pro) |
| `o3-2025-04-16` | $2.0000/M | $8.0000/M | 200,000 | Arena |
| `o3-mini` | $1.1000/M | $4.4000/M | 200,000 | Arena |
| `o3-mini-high` | $1.1000/M | $4.4000/M | 200,000 | Arena |
| `o3-pro` | $20.0000/M | $80.0000/M | 200,000 | OpenRouter (openai/o3-pro) |
| `o4-mini-2025-04-16` | $1.1000/M | $4.4000/M | 200,000 | Arena |
| `gpt-4.1-2025-04-14` | $2.0000/M | $8.0000/M | 1,047,576 | Arena |
| `gpt-4.1-mini-2025-04-14` | $0.4000/M | $1.6000/M | 1,047,576 | Arena |
| `gpt-4.1-nano-2025-04-14` | $0.1000/M | $0.4000/M | 1,047,576 | Arena |
| `gpt-5-chat` | $1.2500/M | $10.0000/M | 128,000 | Arena |
| `gpt-5-high` | $1.2500/M | $10.0000/M | 400,000 | Arena |
| `gpt-5-mini-high` | $0.2500/M | $2.0000/M | 400,000 | Arena |
| `gpt-5-nano-high` | $0.0500/M | $0.4000/M | 400,000 | Arena |
| `gpt-5.1` | $1.2500/M | $10.0000/M | 400,000 | Arena |
| `gpt-5.1-high` | $1.2500/M | $10.0000/M | 400,000 | Arena |
| `gpt-5.2` | $1.7500/M | $14.0000/M | 400,000 | Arena |
| `gpt-5.2-chat-latest-20260210` | $1.7500/M | $14.0000/M | 128,000 | Arena |
| `gpt-5.2-high` | $1.7500/M | $14.0000/M | 400,000 | Arena |
| `gpt-5.3-chat-latest` | $1.7500/M | $14.0000/M | 128,000 | Arena |
| `gpt-5.4` | $2.5000/M | $15.0000/M | 1,050,000 | Arena |
| `gpt-5.4-high` | $2.5000/M | $15.0000/M | 1,050,000 | Arena |
| `gpt-5.4-mini-high` | $0.7500/M | $4.5000/M | 400,000 | Arena |
| `gpt-5.4-nano-high` | $0.2000/M | $1.2500/M | 400,000 | Arena |
| `gpt-5.5` | $5.0000/M | $30.0000/M | 1,050,000 | Arena |
| `gpt-5.5-high` | $5.0000/M | $30.0000/M | 1,050,000 | Arena |
| `gpt-5.5-instant` | $5.0000/M | $30.0000/M | 1,050,000 | Arena |
| `gpt-oss-120b` | $0.0390/M | $0.1800/M | 131,072 | Arena |
| `gpt-oss-20b` | $0.0300/M | $0.1400/M | 131,072 | Arena |
| `o3` | $2.0000/M | $8.0000/M | 200,000 | OpenRouter (openai/o3) |

### 2. Anthropic (Claude Series) Token Pricing
Anthropic has maintained a highly stable sonnet tier ($3/$15) while significantly inflating its Haiku tier across successive versions:
- **Haiku Inflation:** Claude 3 Haiku ($0.25/$1.25) rose to Claude 3.5 Haiku ($0.80/$4.00) and finally Claude Haiku 4.5 ($1.00/$5.00), representing a **4x price inflation** for low-latency tasks.
- **Opus Price Deflation:** Claude 3 Opus and early Claude 4 Opus previews ($15/$75) were dramatically deflated to Claude Opus 4.5/4.6/4.7 ($5/$25), representing a **3x price cut** for the premium tier.

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `claude-3-haiku-20240307` | $0.2500/M | $1.2500/M | 200,000 | Arena |
| `claude-3-sonnet-20240229` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-3-opus-20240229` | $15.0000/M | $75.0000/M | 200,000 | Arena |
| `claude-3-5-haiku-20241022` | $0.8000/M | $4.0000/M | 200,000 | Arena |
| `claude-3-5-sonnet-20240620` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-3-5-sonnet-20241022` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-3-7-sonnet-20250219` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-3-7-sonnet-20250219-thinking-32k` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-haiku-4-5-20251001` | $1.0000/M | $5.0000/M | 200,000 | Arena |
| `claude-sonnet-4-20250514` | $3.0000/M | $15.0000/M | 1,000,000 | Arena |
| `claude-sonnet-4-20250514-thinking-32k` | $3.0000/M | $15.0000/M | 1,000,000 | Arena |
| `claude-sonnet-4-5-20250929` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-sonnet-4-5-20250929-thinking-32k` | $3.0000/M | $15.0000/M | 200,000 | Arena |
| `claude-sonnet-4-6` | $3.0000/M | $15.0000/M | 1,000,000 | Arena |
| `claude-opus-4-1-20250805` | $15.0000/M | $75.0000/M | 200,000 | Arena |
| `claude-opus-4-1-20250805-thinking-16k` | $15.0000/M | $75.0000/M | 200,000 | Arena |
| `claude-opus-4-20250514` | $15.0000/M | $75.0000/M | 200,000 | Arena |
| `claude-opus-4-20250514-thinking-16k` | $15.0000/M | $75.0000/M | 200,000 | Arena |
| `claude-opus-4-5-20251101` | $5.0000/M | $25.0000/M | 200,000 | Arena |
| `claude-opus-4-5-20251101-thinking-32k` | $5.0000/M | $25.0000/M | 200,000 | Arena |
| `claude-opus-4-6` | $5.0000/M | $25.0000/M | 1,000,000 | Arena |
| `claude-opus-4-6-thinking` | $5.0000/M | $25.0000/M | 1,000,000 | Arena |
| `claude-opus-4-7` | $5.0000/M | $25.0000/M | 1,000,000 | Arena |
| `claude-opus-4-7-thinking` | $5.0000/M | $25.0000/M | 1,000,000 | Arena |

### 3. Google (Gemini Series) Token Pricing
Google has introduced some of the most aggressive token price inflation on its Flash line to support reasoning-minimal and agentic capabilities:
- **Flash Inflation:** Gemini 1.5 Flash was slashed to a baseline of $0.075/$0.30. However, Gemini 2.5 Flash ($0.30/$2.50), Gemini 3.0 Flash ($0.50/$3.00), and Gemini 3.5 Flash ($1.50/$9.00) represent up to a **20x Input inflation** and **30x Output inflation** over the 2024 baseline.
- **Pro Tiering:** Gemini 3.1 Pro preview has stabilized at $2.00/$12.00, representing an increase from Gemini 1.5 Pro ($1.25/$5.00).

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `gemini-pro-dev-api` | $0.3500/M | $1.0500/M | 32,760 | Arena |
| `gemini-pro` | $0.3500/M | $1.0500/M | 32,760 | Arena |
| `gemini-1.5-flash-001` | $0.0750/M | $0.3000/M | 1,048,576 | Arena |
| `gemini-1.5-flash-002` | $0.0750/M | $0.3000/M | 1,048,576 | Arena |
| `gemini-1.5-flash-8b-001` | $0.0750/M | $0.3000/M | 1,048,576 | Arena |
| `gemini-1.5-pro-001` | $3.5000/M | $10.5000/M | 2,097,152 | Arena |
| `gemini-1.5-pro-002` | $3.5000/M | $10.5000/M | 2,097,152 | Arena |
| `gemini-2.0-flash-001` | $0.1000/M | $0.4000/M | 1,000,000 | Arena |
| `gemini-2.0-flash-lite-preview-02-05` | $0.0750/M | $0.3000/M | 1,048,576 | Arena |
| `gemini-2.5-flash` | $0.3000/M | $2.5000/M | 1,048,576 | Arena |
| `gemini-2.5-flash-lite-preview-06-17-thinking` | $0.1000/M | $0.4000/M | 1,048,576 | Arena |
| `gemini-2.5-flash-lite-preview-09-2025-no-thinking` | $0.1000/M | $0.4000/M | 1,048,576 | Arena |
| `gemini-2.5-flash-preview-09-2025` | $0.3000/M | $2.5000/M | 1,048,576 | Arena |
| `gemini-2.5-pro` | $1.2500/M | $10.0000/M | 1,048,576 | Arena |
| `gemini-3-flash` | $0.5000/M | $3.0000/M | 1,048,576 | Arena |
| `gemini-3-flash (thinking-minimal)` | $0.5000/M | $3.0000/M | 1,048,576 | Arena |
| `gemini-3-pro` | $2.0000/M | $12.0000/M | 1,048,576 | Arena |
| `gemini-3.1-flash-lite-preview` | $0.2500/M | $1.5000/M | 1,048,576 | Arena |
| `gemini-3.1-pro-preview` | $2.0000/M | $12.0000/M | 1,048,576 | Arena |
| `gemini-3.5-flash` | $1.5000/M | $9.0000/M | 1,048,576 | Arena |
| `gemini-advanced-0514` | N/A | N/A | N/A | Arena |
| `gemma-1.1-2b-it` | N/A | N/A | N/A | Arena |
| `gemma-1.1-7b-it` | $0.0300/M | $0.0900/M | 8,192 | Arena |
| `gemma-2-27b-it` | $0.6500/M | $0.6500/M | 8,192 | Arena |
| `gemma-2-2b-it` | N/A | N/A | N/A | Arena |
| `gemma-2-9b-it` | $0.0300/M | $0.0900/M | 8,192 | Arena |
| `gemma-2b-it` | $0.1000/M | $0.1000/M | N/A | Arena |
| `gemma-3-12b-it` | $0.0400/M | $0.1300/M | 131,072 | Arena |
| `gemma-3-27b-it` | $0.0800/M | $0.1600/M | 131,072 | Arena |
| `gemma-3-4b-it` | $0.0400/M | $0.0800/M | 131,072 | Arena |
| `gemma-3n-e4b-it` | $0.0600/M | $0.1200/M | 32,768 | Arena |
| `gemma-4-26b-a4b` | $0.0000/M | $0.0000/M | 262,144 | OpenRouter (google/gemma-4-26b-a4b-it:free) |
| `gemma-4-31b` | $0.1400/M | $0.4000/M | 262,144 | Arena |
| `gemma-7b-it` | $0.0500/M | $0.0800/M | 8,192 | Arena |
| `palm-2` | $0.5000/M | $0.5000/M | 25,804 | Arena |
