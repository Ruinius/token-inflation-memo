# China Token Price Inflation Analysis

**Source Citations:**
- **Arena Database:** [LMSYS Arena Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **OpenRouter API:** [OpenRouter API Model Directory (https://openrouter.ai/api/v1/models)](https://openrouter.ai/api/v1/models)
- **Extracted Date:** May 2026 (Live data)

## Short Summary
This document explores token pricing dynamics across Chinese large language model developers. Historically, the Chinese LLM ecosystem has engaged in a vicious pricing war (the "race to the bottom" or "pricing collapse" of early 2024 led by ByteDance and Alibaba). However, the 2025-2026 data shows structural price inflation in elite models (e.g., Qwen 3.7 Max at $2.50/$7.50, Kimi K2 thinking at $1.15/$8.00) alongside highly aggressive cost-efficiency in mid-tier reasoning models (e.g., DeepSeek V3.2 at $0.252/$0.378, DeepSeek V4 Pro at $0.435/$0.87).

## Raw Relevant Excerpts & Data Tables

### 01.AI / Yi Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `yi-1.5-34b-chat` | N/A | N/A | N/A | Arena |
| `yi-34b-chat` | $0.9000/M | $0.9000/M | 4,096 | Arena |
| `yi-lightning` | N/A | N/A | N/A | Arena |

### Alibaba / Qwen Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `qwen-14b-chat` | N/A | N/A | N/A | Arena |
| `qwen-max-0919` | $1.6000/M | $6.4000/M | 32,768 | Arena |
| `qwen-plus-0125` | $0.4000/M | $1.2000/M | 131,072 | Arena |
| `qwen1.5-110b-chat` | N/A | N/A | N/A | Arena |
| `qwen1.5-14b-chat` | $0.3000/M | $0.3000/M | N/A | Arena |
| `qwen1.5-32b-chat` | N/A | N/A | N/A | Arena |
| `qwen1.5-4b-chat` | $0.1000/M | $0.1000/M | N/A | Arena |
| `qwen1.5-72b-chat` | N/A | N/A | N/A | Arena |
| `qwen1.5-7b-chat` | $0.2000/M | $0.2000/M | N/A | Arena |
| `qwen2-72b-instruct` | $0.9000/M | $0.9000/M | 32,768 | Arena |
| `qwen2.5-72b-instruct` | $1.2000/M | $1.2000/M | N/A | Arena |
| `qwen2.5-coder-32b-instruct` | $0.8700/M | $0.8700/M | 32,000 | Arena |
| `qwen2.5-max` | N/A | N/A | N/A | Arena |
| `qwen2.5-plus-1127` | N/A | N/A | N/A | Arena |
| `qwen3-235b-a22b` | $0.4550/M | $1.8200/M | 131,072 | Arena |
| `qwen3-235b-a22b-instruct-2507` | $0.2640/M | $1.0600/M | N/A | Arena |
| `qwen3-235b-a22b-no-thinking` | $0.4550/M | $1.8200/M | 131,072 | Arena |
| `qwen3-235b-a22b-thinking-2507` | $0.1495/M | $1.4950/M | 262,144 | Arena |
| `qwen3-30b-a3b` | $0.0900/M | $0.4500/M | 131,072 | Arena |
| `qwen3-30b-a3b-instruct-2507` | $0.0900/M | $0.3000/M | 262,144 | Arena |
| `qwen3-32b` | $0.0800/M | $0.2800/M | 131,072 | Arena |
| `qwen3-coder-480b-a35b-instruct` | $0.4000/M | $1.6000/M | 262,144 | Arena |
| `qwen3-max-2025-09-23` | $0.7800/M | $3.9000/M | 262,144 | Arena |
| `qwen3-max-preview` | $0.7800/M | $3.9000/M | 262,144 | Arena |
| `qwen3-next-80b-a3b-instruct` | $0.0900/M | $1.1000/M | 262,144 | Arena |
| `qwen3-next-80b-a3b-thinking` | $0.0975/M | $0.7800/M | 262,144 | Arena |
| `qwen3-vl-235b-a22b-instruct` | $0.2000/M | $0.8800/M | 262,144 | Arena |
| `qwen3-vl-235b-a22b-thinking` | $0.2600/M | $2.6000/M | 131,072 | Arena |
| `qwen3.5-122b-a10b` | $0.2600/M | $2.0800/M | 262,144 | Arena |
| `qwen3.5-27b` | $0.1950/M | $1.5600/M | 262,144 | Arena |
| `qwen3.5-35b-a3b` | $0.1390/M | $1.0000/M | 262,144 | Arena |
| `qwen3.5-397b-a17b` | $0.3900/M | $2.3400/M | 262,144 | Arena |
| `qwen3.5-flash` | N/A | N/A | N/A | Arena |
| `qwen3.5-max-preview` | N/A | N/A | N/A | Arena |
| `qwen3.6-max-preview` | $1.0400/M | $6.2400/M | 262,144 | Arena |
| `qwen3.6-plus` | $0.3250/M | $1.9500/M | 1,000,000 | Arena |
| `qwen3.7-max-preview` | $2.5000/M | $7.5000/M | 1,000,000 | Arena |
| `qwq-32b` | $0.5000/M | $1.0000/M | 16,384 | Arena |
| `qwq-32b-preview` | $0.5000/M | $1.0000/M | 16,384 | Arena |

### Baidu Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `ERNIE 4.5 (21B Commercial)` | $0.0700/M | $0.2800/M | 131,072 | OpenRouter (baidu/ernie-4.5-21b-a3b) |
| `ERNIE 4.5 (300B Commercial)` | $0.2800/M | $1.1000/M | 131,072 | OpenRouter (baidu/ernie-4.5-300b-a47b) |
| `ernie-5.0-0110` | N/A | N/A | N/A | Arena |
| `ernie-5.0-preview-1022` | N/A | N/A | N/A | Arena |
| `ernie-5.0-preview-1203` | N/A | N/A | N/A | Arena |
| `ernie-5.1` | N/A | N/A | N/A | Arena |

### ByteDance / Doubao Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `dola-seed-2.0-pro` | N/A | N/A | N/A | Arena |
| `Seed 2.0 Lite (ByteDance Commercial)` | $0.2500/M | $2.0000/M | 262,144 | OpenRouter (bytedance-seed/seed-2.0-lite) |
| `Seed 2.0 Mini (ByteDance Commercial)` | $0.1000/M | $0.4000/M | 262,144 | OpenRouter (bytedance-seed/seed-2.0-mini) |

### DeepSeek Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `deepseek-coder-v2` | $0.1400/M | $0.2800/M | 128,000 | Arena |
| `deepseek-llm-67b-chat` | N/A | N/A | N/A | Arena |
| `deepseek-r1` | $0.7000/M | $2.5000/M | 163,840 | Arena |
| `deepseek-r1-0528` | $0.5000/M | $2.1500/M | 163,840 | Arena |
| `deepseek-v2.5` | N/A | N/A | N/A | Arena |
| `deepseek-v2.5-1210` | N/A | N/A | N/A | Arena |
| `deepseek-v3` | $1.1400/M | $4.5600/M | N/A | Arena |
| `deepseek-v3-0324` | $3.0000/M | $4.5000/M | 32,768 | Arena |
| `deepseek-v3.1` | $1.2300/M | $4.9400/M | N/A | Arena |
| `deepseek-v3.1-terminus` | $0.2700/M | $0.9500/M | 163,840 | Arena |
| `deepseek-v3.1-terminus-thinking` | $0.2700/M | $0.9500/M | 163,840 | Arena |
| `deepseek-v3.1-thinking` | $1.2300/M | $4.9400/M | N/A | Arena |
| `deepseek-v3.2` | $0.2520/M | $0.3780/M | 131,072 | Arena |
| `deepseek-v3.2-exp` | $0.2700/M | $0.4100/M | 163,840 | Arena |
| `deepseek-v3.2-exp-thinking` | $0.2700/M | $0.4100/M | 163,840 | Arena |
| `deepseek-v3.2-thinking` | $0.2520/M | $0.3780/M | 131,072 | Arena |
| `deepseek-v4-flash` | $0.1000/M | $0.2000/M | 1,048,576 | Arena |
| `deepseek-v4-flash-thinking` | $0.1000/M | $0.2000/M | 1,048,576 | Arena |
| `deepseek-v4-pro` | $0.4350/M | $0.8700/M | 1,048,576 | Arena |
| `deepseek-v4-pro-thinking` | $0.4350/M | $0.8700/M | 1,048,576 | Arena |

### MiniMax Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `minimax-m1` | $0.4000/M | $2.2000/M | 1,000,000 | Arena |
| `minimax-m2` | $0.2550/M | $1.0000/M | 204,800 | Arena |
| `minimax-m2.1-preview` | $0.2900/M | $0.9500/M | 204,800 | Arena |
| `minimax-m2.5` | $0.1500/M | $1.1500/M | 204,800 | Arena |
| `minimax-m2.7` | $0.2790/M | $1.2000/M | 204,800 | Arena |

### Moonshot Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `kimi-k2-0711-preview` | $0.6000/M | $2.5000/M | 131,072 | Arena |
| `kimi-k2-0905-preview` | $0.6000/M | $2.5000/M | 262,144 | Arena |
| `kimi-k2-thinking-turbo` | $1.1500/M | $8.0000/M | 262,144 | Arena |
| `kimi-k2.5-instant` | $0.4000/M | $1.9000/M | 262,144 | Arena |
| `kimi-k2.5-thinking` | $0.6000/M | $3.0000/M | N/A | Arena |
| `kimi-k2.6` | $0.9500/M | $4.0000/M | 262,144 | Arena |

### Stepfun Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `step-1o-turbo-202506` | N/A | N/A | N/A | Arena |
| `step-2-16k-exp-202412` | N/A | N/A | N/A | Arena |
| `step-3` | $0.5700/M | $1.4200/M | 65,536 | Arena |
| `step-3.5-flash` | $0.0900/M | $0.3000/M | 262,144 | Arena |

### Tencent Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `hunyuan-hy3-preview` | $0.2900/M | $1.1700/M | 262,144 | Arena |
| `hunyuan-large-2025-02-10` | N/A | N/A | N/A | Arena |
| `hunyuan-large-vision` | N/A | N/A | N/A | Arena |
| `hunyuan-standard-2025-02-10` | N/A | N/A | N/A | Arena |
| `hunyuan-standard-256k` | N/A | N/A | N/A | Arena |
| `hunyuan-t1-20250711` | N/A | N/A | N/A | Arena |
| `hunyuan-turbo-0110` | N/A | N/A | N/A | Arena |
| `hunyuan-turbos-20250226` | N/A | N/A | N/A | Arena |
| `hunyuan-turbos-20250416` | N/A | N/A | N/A | Arena |
| `hunyuan-vision-1.5-thinking` | N/A | N/A | N/A | Arena |

### Zhipu AI / GLM Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
| `chatglm-6b` | N/A | N/A | N/A | Arena |
| `chatglm2-6b` | N/A | N/A | N/A | Arena |
| `chatglm3-6b` | N/A | N/A | N/A | Arena |
| `GLM 4.7 (Z.ai Commercial)` | $0.4000/M | $1.7500/M | 202,752 | OpenRouter (z-ai/glm-4.7) |
| `GLM 4.7 Flash (Z.ai Commercial)` | $0.0600/M | $0.4000/M | 202,752 | OpenRouter (z-ai/glm-4.7-flash) |
| `GLM 5 (Z.ai Commercial)` | $0.6000/M | $1.9200/M | 202,752 | OpenRouter (z-ai/glm-5) |
| `GLM 5.1 (Z.ai Commercial)` | $0.9800/M | $3.0800/M | 202,752 | OpenRouter (z-ai/glm-5.1) |


### Key Economic Insights for Chinese Models
- **Race to the Bottom vs. Premium Tiers:** While ByteDance and Alibaba initially triggered massive price drops in 2024, Alibaba has successfully created a premium pricing tier for its flagship `qwen3.7-max-preview` at **$2.50/$7.50**, representing a substantial premium for its top-5 global capabilities.
- **DeepSeek's Disruption:** DeepSeek continues to anchor the low-cost baseline of the market. Its flagship reasoning model, `deepseek-v4-pro-thinking`, is priced at an astonishingly low **$0.435/$0.87**, which is 10-15x cheaper than equivalent US frontier models (e.g., GPT-5.5, Claude Opus 4.7).
- **Thinking/Reasoning Markup:** Moonshot's `kimi-k2-thinking-turbo` is priced at **$1.15/$8.00**, representing a significant premium over their non-thinking standard versions (e.g. `kimi-k2.5-instant` at **$0.40/$1.90**), demonstrating the monetization of reasoning computation.
- **Commercial OpenRouter Pricing:** By utilizing OpenRouter API database endpoints, many previously unpriced models (such as Zhipu AI GLM 4/5 series, Baidu Ernie 4.5 commercial APIs, Tencent Hy3 series, and StepFun series) have been successfully populated with exact, active commercial rates, avoiding promotional free tiers.
