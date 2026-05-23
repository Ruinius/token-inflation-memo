# Chinese Model Families Performance Improvements

**Source Citation:**
- **Text Leaderboard:** [Arena Text Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **Coding Leaderboard:** [Arena Coding Leaderboard (https://arena.ai/leaderboard/text/coding)](https://arena.ai/leaderboard/text/coding)

## Short Summary
This document analyzes the performance trajectory (measured via Elo ratings on the Arena platform) of the primary Chinese model families. The data shows a breathtaking surge in capabilities: from mid-tier baselines (e.g., Qwen 1.5 and DeepSeek LLM 67B in the 1180-1230 Elo range), Chinese frontier models have caught up to and occasionally surpassed US models, with Alibaba's Qwen 3.7 Max achieving an elite **1475.21 Elo** in Text and **1524.61 Elo** in Coding, and DeepSeek V4 Pro reaching **1458.66 Elo** in Text and **1503.57 Elo** in Coding.

## Raw Relevant Excerpts & Performance Tables

### 1. Chinese Models Text / Chat Performance Table
The Text Elo ratings represent open-ended conversational utility, reasoning, math, and instruction-following.

| Organization | Model Family & Version | Model ID | Text Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
| Alibaba | Qwen 1.5 (72B Chat baseline) | `qwen1.5-72b-chat` | **1232.21** | Rank 275 |
| Alibaba | Qwen 2 (72B Instruct) | `qwen2-72b-instruct` | **1260.76** | Rank 259 |
| Alibaba | Qwen 2.5 (72B Instruct) | `qwen2.5-72b-instruct` | **1302.51** | Rank 232 |
| Alibaba | Qwen 2.5 Coder (32B) | `qwen2.5-coder-32b-instruct` | **1270.07** | Rank 255 |
| Alibaba | Qwen 3 (235B Instruct) | `qwen3-235b-a22b-instruct-2507` | **1422.99** | Rank 77 |
| Alibaba | Qwen 3 Max (2025-09) | `qwen3-max-2025-09-23` | **1424.11** | Rank 74 |
| Alibaba | Qwen 3.5 (122B) | `qwen3.5-122b-a10b` | **1417.56** | Rank 85 |
| Alibaba | Qwen 3.6 Plus | `qwen3.6-plus` | **1444.05** | Rank 52 |
| Alibaba | Qwen 3.7 Max Preview (Frontier) | `qwen3.7-max-preview` | **1475.21** | Rank 14 |
| DeepSeek | DeepSeek LLM (67B baseline) | `deepseek-llm-67b-chat` | **1183.29** | Rank 298 |
| DeepSeek | DeepSeek Coder V2 | `deepseek-coder-v2` | **1263.81** | Rank 258 |
| DeepSeek | DeepSeek R1 (Reasoning, early) | `deepseek-r1` | **1397.82** | Rank 113 |
| DeepSeek | DeepSeek V3 (Late 2024) | `deepseek-v3` | **1358.27** | Rank 156 |
| DeepSeek | DeepSeek V3.1 Thinking | `deepseek-v3.1-thinking` | **1416.88** | Rank 89 |
| DeepSeek | DeepSeek V3.2 Thinking | `deepseek-v3.2-thinking` | **1422.23** | Rank 80 |
| DeepSeek | DeepSeek V4 Flash Thinking | `deepseek-v4-flash-thinking` | **1439.61** | Rank 55 |
| DeepSeek | DeepSeek V4 Pro (Frontier) | `deepseek-v4-pro` | **1458.66** | Rank 32 |
| Moonshot | Kimi K2 (0711 baseline) | `kimi-k2-0711-preview` | **1417.19** | Rank 88 |
| Moonshot | Kimi K2.5 Thinking | `kimi-k2.5-thinking` | **1449.20** | Rank 43 |
| Moonshot | Kimi K2.6 (Frontier) | `kimi-k2.6` | **1462.24** | Rank 29 |
| MiniMax | MiniMax M1 (Baseline) | `minimax-m1` | **1363.58** | Rank 151 |
| MiniMax | MiniMax M2.5 | `minimax-m2.5` | **1393.62** | Rank 121 |
| MiniMax | MiniMax M2.7 (Frontier) | `minimax-m2.7` | **1408.88** | Rank 102 |
| StepFun | Step 3 (Baseline) | `step-3` | **1348.20** | Rank 167 |
| StepFun | Step 3.5 Flash | `step-3.5-flash` | **1394.92** | Rank 119 |

### 2. Chinese Models Coding Performance Table
Coding Elo represents performance on software engineering tasks, logic, debugging, and code generation.

| Organization | Model Family & Version | Model ID | Coding Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
| Alibaba | Qwen 1.5 (72B Chat baseline) | `qwen1.5-72b-chat` | **1273.16** | Rank 270 |
| Alibaba | Qwen 2 (72B Instruct) | `qwen2-72b-instruct` | **1295.29** | Rank 256 |
| Alibaba | Qwen 2.5 (72B Instruct) | `qwen2.5-72b-instruct` | **1355.02** | Rank 210 |
| Alibaba | Qwen 2.5 Coder (32B) | `qwen2.5-coder-32b-instruct` | **1341.52** | Rank 224 |
| Alibaba | Qwen 3 (235B Instruct) | `qwen3-235b-a22b-instruct-2507` | **1471.81** | Rank 71 |
| Alibaba | Qwen 3 Max (2025-09) | `qwen3-max-2025-09-23` | **1474.45** | Rank 67 |
| Alibaba | Qwen 3.5 (122B) | `qwen3.5-122b-a10b` | **1455.52** | Rank 98 |
| Alibaba | Qwen 3.6 Plus | `qwen3.6-plus` | **1492.77** | Rank 50 |
| Alibaba | Qwen 3.7 Max Preview (Frontier) | `qwen3.7-max-preview` | **1524.61** | Rank 9 |
| DeepSeek | DeepSeek LLM (67B baseline) | `deepseek-llm-67b-chat` | **1215.78** | Rank 301 |
| DeepSeek | DeepSeek Coder V2 | `deepseek-coder-v2` | **1341.46** | Rank 225 |
| DeepSeek | DeepSeek R1 (Reasoning, early) | `deepseek-r1` | **1444.09** | Rank 111 |
| DeepSeek | DeepSeek V3 (Late 2024) | `deepseek-v3` | **1387.19** | Rank 172 |
| DeepSeek | DeepSeek V3.1 Thinking | `deepseek-v3.1-thinking` | **1456.53** | Rank 96 |
| DeepSeek | DeepSeek V3.2 Thinking | `deepseek-v3.2-thinking` | **1475.80** | Rank 65 |
| DeepSeek | DeepSeek V4 Flash Thinking | `deepseek-v4-flash-thinking` | **1481.77** | Rank 59 |
| DeepSeek | DeepSeek V4 Pro (Frontier) | `deepseek-v4-pro` | **1503.57** | Rank 35 |
| Moonshot | Kimi K2 (0711 baseline) | `kimi-k2-0711-preview` | **1459.42** | Rank 90 |
| Moonshot | Kimi K2.5 Thinking | `kimi-k2.5-thinking` | **1505.81** | Rank 32 |
| Moonshot | Kimi K2.6 (Frontier) | `kimi-k2.6` | **1520.58** | Rank 12 |
| MiniMax | MiniMax M1 (Baseline) | `minimax-m1` | **1415.76** | Rank 146 |
| MiniMax | MiniMax M2.5 | `minimax-m2.5` | **1448.22** | Rank 104 |
| MiniMax | MiniMax M2.7 (Frontier) | `minimax-m2.7` | **1468.99** | Rank 73 |
| StepFun | Step 3 (Baseline) | `step-3` | **1407.48** | Rank 153 |
| StepFun | Step 3.5 Flash | `step-3.5-flash` | **1448.83** | Rank 103 |

### 3. Key Observations on Chinese Model Evolution
- **Closing the Gap:** Chinese frontier models are now fully competitive with top-tier US models. Alibaba's `qwen3.7-max-preview` (Text Elo: **1475.21**) ranks in the absolute top-tier globally, matching OpenAI's `gpt-5.5` and Anthropic's `claude-opus-4-7`.
- **The Rise of DeepSeek:** DeepSeek has shown exceptional and steady gains, climbing over **270 Elo points** from `deepseek-llm-67b-chat` (1183.29) to `deepseek-v4-pro` (1458.66), solidifying its position as a global leader in highly cost-efficient performance.
- **Strong Coding Performance:** Alibaba's Qwen and DeepSeek have both built exceptional coding capabilities. Qwen 3.7 Max achieves **1524.61 Elo** in coding, while DeepSeek V4 Pro reaches **1503.57 Elo**, putting both ahead of many major US models (such as Gemini 3.0 Pro and GPT-4.5 Preview).
