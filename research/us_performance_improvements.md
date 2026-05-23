# US Model Families Performance Improvements

**Source Citation:**
- **Text Leaderboard:** [Arena Text Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **Coding Leaderboard:** [Arena Coding Leaderboard (https://arena.ai/leaderboard/text/coding)](https://arena.ai/leaderboard/text/coding)

## Short Summary
This analysis compiles the performance trajectory (measured via Elo ratings on the Arena platform) of the main US model families for both general Text/Chat capabilities and dedicated Coding capability. The data showcases massive progress: OpenAI's GPT family gained **+280 Elo** (Text) and **+265 Elo** (Coding) from GPT-3.5 to GPT-5.5. Anthropic's Claude family climbed from 1260 Elo to an elite **1559 Elo** on coding tasks. Google's Gemini family achieved a **+266 Elo** Text improvement and **+277 Elo** Coding improvement, closing the gap with OpenAI and Anthropic.

## Raw Relevant Excerpts & Performance Tables

### 1. General Text / Chat Performance Table
The Text Elo ratings represent open-ended conversational utility, reasoning, math, and instruction-following.

| Organization | Model Family & Version | Model ID | Text Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
| OpenAI | GPT-3.5 Turbo (1106) | `gpt-3.5-turbo-1106` | **1201.65** | Rank 290 |
| OpenAI | GPT-4 (0314 baseline) | `gpt-4-0314` | **1286.06** | Rank 241 |
| OpenAI | GPT-4 Turbo (2024-04-09) | `gpt-4-turbo-2024-04-09` | **1323.55** | Rank 199 |
| OpenAI | GPT-4o (2024-05-13) | `gpt-4o-2024-05-13` | **1345.36** | Rank 176 |
| OpenAI | o1 (Reasoning, 2024-12) | `o1-2024-12-17` | **1401.73** | Rank 109 |
| OpenAI | GPT-4.5 Preview | `gpt-4.5-preview-2025-02-27` | **1444.38** | Rank 51 |
| OpenAI | GPT-5 Chat | `gpt-5-chat` | **1426.56** | Rank 71 |
| OpenAI | GPT-5.2 Chat | `gpt-5.2-chat-latest-20260210` | **1477.04** | Rank 13 |
| OpenAI | GPT-5.4 High | `gpt-5.4-high` | **1479.60** | Rank 10 |
| OpenAI | GPT-5.5 High (Frontier) | `gpt-5.5-high` | **1481.32** | Rank 8 |
| Anthropic | Claude 3 Haiku | `claude-3-haiku-20240307` | **1260.30** | Rank 261 |
| Anthropic | Claude 3 Sonnet | `claude-3-sonnet-20240229` | **1280.11** | Rank 246 |
| Anthropic | Claude 3 Opus (Baseline) | `claude-3-opus-20240229` | **1321.01** | Rank 205 |
| Anthropic | Claude 3.5 Sonnet (2024-10) | `claude-3-5-sonnet-20241022` | **1372.17** | Rank 145 |
| Anthropic | Claude 3.7 Sonnet (Thinking) | `claude-3-7-sonnet-20250219-thinking-32k` | **1386.69** | Rank 131 |
| Anthropic | Claude Sonnet 4.5 | `claude-sonnet-4-5-20250929` | **1453.92** | Rank 38 |
| Anthropic | Claude Sonnet 4.6 (Latest) | `claude-sonnet-4-6` | **1468.33** | Rank 22 |
| Anthropic | Claude Opus 4.1 | `claude-opus-4-1-20250805` | **1446.89** | Rank 48 |
| Anthropic | Claude Opus 4.5 | `claude-opus-4-5-20251101` | **1468.11** | Rank 23 |
| Anthropic | Claude Opus 4.7 Thinking (Frontier) | `claude-opus-4-7-thinking` | **1500.25** | Rank 2 |
| Google | Gemini 1.0 Pro | `gemini-pro` | **1221.46** | Rank 283 |
| N/A | Gemini 1.5 Flash (001) | `gemini-1.5-flash-2024-05-14` | **N/A** | Rank N/A |
| N/A | Gemini 1.5 Pro (001) | `gemini-1.5-pro-2024-05-14` | **N/A** | Rank N/A |
| N/A | Gemini 2.0 Flash Lite | `gemini-2.0-flash-lite` | **N/A** | Rank N/A |
| Google | Gemini 2.5 Flash | `gemini-2.5-flash` | **1410.69** | Rank 98 |
| Google | Gemini 2.5 Pro | `gemini-2.5-pro` | **1446.42** | Rank 49 |
| Google | Gemini 3 Flash | `gemini-3-flash` | **1473.32** | Rank 17 |
| Google | Gemini 3 Pro | `gemini-3-pro` | **1485.82** | Rank 7 |
| Google | Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` | **1488.18** | Rank 6 |
| Google | Gemini 3.5 Flash (Latest) | `gemini-3.5-flash` | **1480.04** | Rank 9 |

### 2. Coding Performance Table
Coding Elo represents performance on software engineering tasks, logic, debugging, and code generation.

| Organization | Model Family & Version | Model ID | Coding Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
| OpenAI | GPT-3.5 Turbo (1106) | `gpt-3.5-turbo-1106` | **1259.98** | Rank 279 |
| OpenAI | GPT-4 (0314 baseline) | `gpt-4-0314` | **1327.31** | Rank 236 |
| OpenAI | GPT-4 Turbo (2024-04-09) | `gpt-4-turbo-2024-04-09` | **1346.43** | Rank 219 |
| OpenAI | GPT-4o (2024-05-13) | `gpt-4o-2024-05-13` | **1368.49** | Rank 192 |
| OpenAI | o1 (Reasoning, 2024-12) | `o1-2024-12-17` | **1432.41** | Rank 129 |
| OpenAI | GPT-4.5 Preview | `gpt-4.5-preview-2025-02-27` | **1458.61** | Rank 92 |
| OpenAI | GPT-5 Chat | `gpt-5-chat` | **1463.16** | Rank 86 |
| OpenAI | GPT-5.2 Chat | `gpt-5.2-chat-latest-20260210` | **1516.39** | Rank 19 |
| OpenAI | GPT-5.4 High | `gpt-5.4-high` | **1525.48** | Rank 8 |
| OpenAI | GPT-5.5 High (Frontier) | `gpt-5.5-high` | **1513.05** | Rank 23 |
| Anthropic | Claude 3 Haiku | `claude-3-haiku-20240307` | **1299.29** | Rank 255 |
| Anthropic | Claude 3 Sonnet | `claude-3-sonnet-20240229` | **1316.25** | Rank 238 |
| Anthropic | Claude 3 Opus (Baseline) | `claude-3-opus-20240229` | **1352.80** | Rank 213 |
| Anthropic | Claude 3.5 Sonnet (2024-10) | `claude-3-5-sonnet-20241022` | **1433.46** | Rank 124 |
| Anthropic | Claude 3.7 Sonnet (Thinking) | `claude-3-7-sonnet-20250219-thinking-32k` | **1450.51** | Rank 102 |
| Anthropic | Claude Sonnet 4.5 | `claude-sonnet-4-5-20250929` | **1513.19** | Rank 22 |
| Anthropic | Claude Sonnet 4.6 (Latest) | `claude-sonnet-4-6` | **1521.93** | Rank 11 |
| Anthropic | Claude Opus 4.1 | `claude-opus-4-1-20250805` | **1505.02** | Rank 34 |
| Anthropic | Claude Opus 4.5 | `claude-opus-4-5-20251101` | **1520.11** | Rank 13 |
| Anthropic | Claude Opus 4.7 Thinking (Frontier) | `claude-opus-4-7-thinking` | **1558.99** | Rank 1 |
| Google | Gemini 1.0 Pro | `gemini-pro` | **1246.92** | Rank 287 |
| N/A | Gemini 1.5 Flash (001) | `gemini-1.5-flash-2024-05-14` | **N/A** | Rank N/A |
| N/A | Gemini 1.5 Pro (001) | `gemini-1.5-pro-2024-05-14` | **N/A** | Rank N/A |
| N/A | Gemini 2.0 Flash Lite | `gemini-2.0-flash-lite` | **N/A** | Rank N/A |
| Google | Gemini 2.5 Flash | `gemini-2.5-flash` | **1423.00** | Rank 140 |
| Google | Gemini 2.5 Pro | `gemini-2.5-pro` | **1465.30** | Rank 81 |
| Google | Gemini 3 Flash | `gemini-3-flash` | **1509.03** | Rank 30 |
| Google | Gemini 3 Pro | `gemini-3-pro` | **1518.60** | Rank 15 |
| Google | Gemini 3.1 Pro Preview | `gemini-3.1-pro-preview` | **1524.52** | Rank 10 |
| Google | Gemini 3.5 Flash (Latest) | `gemini-3.5-flash` | **1507.34** | Rank 31 |

### 3. Key Observations on US Model Evolution
- **Convergence at the Frontier:** In early 2026, the elite tier of model performance has converged around the **1480-1500 Elo** range for Text and **1510-1560 Elo** for Coding.
- **Claude's Coding Dominance:** Anthropic's `claude-opus-4-7-thinking` holds the absolute #1 position in Coding with an Elo of **1558.99**, closely followed by `gpt-5.2-chat-latest-20260210` at **1516.39** and `gemini-3.1-pro-preview` at **1524.52**.
- **Reasoning vs. Non-Reasoning Deltas:** High-reasoning and "Thinking" versions typically add **+10 to +30 Elo** points on Text and up to **+50 Elo** points on Coding over their non-thinking counterparts (e.g., Claude 3.7 Sonnet Thinking vs Non-Thinking, Claude Opus 4.7 Thinking vs Non-Thinking).
