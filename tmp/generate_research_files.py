import json
import os

def load_data():
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
    return text_data, coding_data

def generate_us_price_inflation(text_data, coding_data):
    # Topic 1: US Token Price Inflation (ChatGPT, Claude, Gemini successive versions)
    # We will build separate tables for ChatGPT, Claude, and Gemini
    
    # ChatGPT / OpenAI
    openai_models = []
    for item in text_data + coding_data:
        if item.get('modelOrganization', '').lower() == 'openai':
            name = item.get('modelDisplayName', '')
            if name not in [m['name'] for m in openai_models]:
                openai_models.append({
                    'name': name,
                    'input': item.get('inputPricePerMillion'),
                    'output': item.get('outputPricePerMillion'),
                    'context': item.get('contextLength')
                })
    # Sort OpenAI models by some logical sequence
    # baseline gpt-3.5, then gpt-4, then gpt-4o, then reasoning models, then gpt-5/gpt-5.x, then gpt-4.1
    # We can write a custom sort or just let it sort alphabetically or by category
    def openai_key(m):
        n = m['name'].lower()
        if 'gpt-3.5' in n: return (0, n)
        if 'gpt-4-' in n or 'gpt-4o' in n or 'gpt-4.5' in n: return (1, n)
        if 'o1-' in n: return (2, n)
        if 'gpt-4.1' in n: return (3, n)
        if 'gpt-5' in n: return (4, n)
        return (5, n)
    openai_models.sort(key=openai_key)
    
    # Claude / Anthropic
    claude_models = []
    for item in text_data + coding_data:
        if item.get('modelOrganization', '').lower() == 'anthropic':
            name = item.get('modelDisplayName', '')
            if name not in [m['name'] for m in claude_models]:
                claude_models.append({
                    'name': name,
                    'input': item.get('inputPricePerMillion'),
                    'output': item.get('outputPricePerMillion'),
                    'context': item.get('contextLength')
                })
    def claude_key(m):
        n = m['name'].lower()
        if 'claude-3-haiku' in n: return (0, n)
        if 'claude-3-sonnet' in n: return (1, n)
        if 'claude-3-opus' in n: return (2, n)
        if 'claude-3-5' in n: return (3, n)
        if 'claude-3-7' in n: return (4, n)
        if 'claude-haiku-4' in n: return (5, n)
        if 'claude-sonnet-4' in n: return (6, n)
        if 'claude-opus-4' in n: return (7, n)
        return (8, n)
    claude_models.sort(key=claude_key)
    
    # Gemini / Google
    gemini_models = []
    for item in text_data + coding_data:
        if item.get('modelOrganization', '').lower() == 'google':
            name = item.get('modelDisplayName', '')
            if 'gemini' in name.lower() and name not in [m['name'] for m in gemini_models]:
                gemini_models.append({
                    'name': name,
                    'input': item.get('inputPricePerMillion'),
                    'output': item.get('outputPricePerMillion'),
                    'context': item.get('contextLength')
                })
    def gemini_key(m):
        n = m['name'].lower()
        if 'pro-dev-api' in n: return (0, n)
        if 'gemini-pro' in n: return (1, n)
        if '1.5-flash' in n: return (2, n)
        if '1.5-pro' in n: return (3, n)
        if '2.0-flash' in n: return (4, n)
        if '2.5-flash' in n: return (5, n)
        if '2.5-pro' in n: return (6, n)
        if '3-flash' in n: return (7, n)
        if '3-pro' in n: return (8, n)
        if '3.1' in n: return (9, n)
        if '3.5' in n: return (10, n)
        return (11, n)
    gemini_models.sort(key=gemini_key)
    
    # Helper to generate table rows
    def gen_rows(models):
        rows = []
        for m in models:
            inp = f"${m['input']}/M" if m['input'] is not None else "N/A"
            outp = f"${m['output']}/M" if m['output'] is not None else "N/A"
            ctx = f"{m['context']:,}" if m['context'] is not None else "N/A"
            rows.append(f"| `{m['name']}` | {inp} | {outp} | {ctx} |")
        return "\n".join(rows)
        
    markdown_content = f"""# US Token Price Inflation Analysis

**Source Citation:**
- **Text Leaderboard:** [Arena Text Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **Coding Leaderboard:** [Arena Coding Leaderboard (https://arena.ai/leaderboard/text/coding)](https://arena.ai/leaderboard/text/coding)
- **Extracted State Date:** May 2026 (Live data)

## Short Summary
This document provides a highly structured analysis of token pricing across successive generations of the three dominant US model families: OpenAI (ChatGPT/GPT series), Anthropic (Claude), and Google (Gemini). It reveals a clear "bifurcation of token economics" in 2025–2026: while baseline, high-throughput models (e.g., GPT-4.1-nano, Gemini 2.0/2.5 Flash Lite) continued to experience price deflation, advanced reasoning-intensive and premier frontier models (e.g., GPT-4.5 Preview at $75/$150, Gemini 3.5 Flash at $1.5/$9, and advanced thinking tiers) introduced substantial price inflation due to high compute/reasoning overhead.

## Raw Relevant Excerpts & Data Tables

### 1. OpenAI (ChatGPT / GPT / o1 Series) Token Pricing
OpenAI's pricing trajectory shows a massive 2024 decline from GPT-4 ($30/$60) down to GPT-4o mini ($0.15/$0.60), followed by two inflationary vectors in 2025-2026:
1. **The Reasoning Premium:** `o1-2024-12-17` at $15/$60 and the premium `gpt-4.5-preview-2025-02-27` at $75/$150 represent a massive markup for deep thinking capabilities.
2. **Next-Gen Tiering:** The GPT-5.x line introduces structured scaling (Nano/Mini/Base/High) with higher output costs ($10-$15/M) reflecting larger agentic execution budgets.

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length |
| :--- | :--- | :--- | :--- |
{gen_rows(openai_models)}

### 2. Anthropic (Claude Series) Token Pricing
Anthropic has maintained a highly stable sonnet tier ($3/$15) while significantly inflating its Haiku tier across successive versions:
- **Haiku Inflation:** Claude 3 Haiku ($0.25/$1.25) rose to Claude 3.5 Haiku ($0.80/$4.00) and finally Claude Haiku 4.5 ($1.00/$5.00), representing a **4x price inflation** for low-latency tasks.
- **Opus Price Deflation:** Claude 3 Opus and early Claude 4 Opus previews ($15/$75) were dramatically deflated to Claude Opus 4.5/4.6/4.7 ($5/$25), representing a **3x price cut** for the premium tier.

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length |
| :--- | :--- | :--- | :--- |
{gen_rows(claude_models)}

### 3. Google (Gemini Series) Token Pricing
Google has introduced some of the most aggressive token price inflation on its Flash line to support reasoning-minimal and agentic capabilities:
- **Flash Inflation:** Gemini 1.5 Flash was slashed to a baseline of $0.075/$0.30. However, Gemini 2.5 Flash ($0.30/$2.50), Gemini 3.0 Flash ($0.50/$3.00), and Gemini 3.5 Flash ($1.50/$9.00) represent up to a **20x Input inflation** and **30x Output inflation** over the 2024 baseline.
- **Pro Tiering:** Gemini 3.1 Pro preview has stabilized at $2.00/$12.00, representing an increase from Gemini 1.5 Pro ($1.25/$5.00).

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length |
| :--- | :--- | :--- | :--- |
{gen_rows(gemini_models)}
"""
    os.makedirs("research", exist_ok=True)
    with open("research/us_token_price_inflation.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/us_token_price_inflation.md")

def generate_us_performance_improvements(text_data, coding_data):
    # Topic 2: US Performance Improvements (One table for Text, one table for Coding)
    # We will identify successive models from OpenAI, Anthropic, Google and capture their ELO ratings.
    
    # We will construct a curated list of models representing successive versions
    openai_seq = [
        ('GPT-3.5 Turbo (1106)', 'gpt-3.5-turbo-1106'),
        ('GPT-4 (0314 baseline)', 'gpt-4-0314'),
        ('GPT-4 Turbo (2024-04-09)', 'gpt-4-turbo-2024-04-09'),
        ('GPT-4o (2024-05-13)', 'gpt-4o-2024-05-13'),
        ('o1 (Reasoning, 2024-12)', 'o1-2024-12-17'),
        ('GPT-4.5 Preview', 'gpt-4.5-preview-2025-02-27'),
        ('GPT-5 Chat', 'gpt-5-chat'),
        ('GPT-5.2 Chat', 'gpt-5.2-chat-latest-20260210'),
        ('GPT-5.4 High', 'gpt-5.4-high'),
        ('GPT-5.5 High (Frontier)', 'gpt-5.5-high')
    ]
    
    claude_seq = [
        ('Claude 3 Haiku', 'claude-3-haiku-20240307'),
        ('Claude 3 Sonnet', 'claude-3-sonnet-20240229'),
        ('Claude 3 Opus (Baseline)', 'claude-3-opus-20240229'),
        ('Claude 3.5 Sonnet (2024-10)', 'claude-3-5-sonnet-20241022'),
        ('Claude 3.7 Sonnet (Thinking)', 'claude-3-7-sonnet-20250219-thinking-32k'),
        ('Claude Sonnet 4.5', 'claude-sonnet-4-5-20250929'),
        ('Claude Sonnet 4.6 (Latest)', 'claude-sonnet-4-6'),
        ('Claude Opus 4.1', 'claude-opus-4-1-20250805'),
        ('Claude Opus 4.5', 'claude-opus-4-5-20251101'),
        ('Claude Opus 4.7 Thinking (Frontier)', 'claude-opus-4-7-thinking')
    ]
    
    gemini_seq = [
        ('Gemini 1.0 Pro', 'gemini-pro'),
        ('Gemini 1.5 Flash (001)', 'gemini-1.5-flash-2024-05-14'),
        ('Gemini 1.5 Pro (001)', 'gemini-1.5-pro-2024-05-14'),
        ('Gemini 2.0 Flash Lite', 'gemini-2.0-flash-lite'),
        ('Gemini 2.5 Flash', 'gemini-2.5-flash'),
        ('Gemini 2.5 Pro', 'gemini-2.5-pro'),
        ('Gemini 3 Flash', 'gemini-3-flash'),
        ('Gemini 3 Pro', 'gemini-3-pro'),
        ('Gemini 3.1 Pro Preview', 'gemini-3.1-pro-preview'),
        ('Gemini 3.5 Flash (Latest)', 'gemini-3.5-flash')
    ]
    
    text_dict = {item['modelDisplayName']: item for item in text_data}
    coding_dict = {item['modelDisplayName']: item for item in coding_data}
    
    # Build text rows
    text_rows = []
    for label, code in openai_seq + claude_seq + gemini_seq:
        item = text_dict.get(code, {})
        rating = f"{item['rating']:.2f}" if 'rating' in item else "N/A"
        rank = item.get('rank', 'N/A')
        org = item.get('modelOrganization', 'N/A')
        text_rows.append(f"| {org} | {label} | `{code}` | **{rating}** | Rank {rank} |")
        
    # Build coding rows
    coding_rows = []
    for label, code in openai_seq + claude_seq + gemini_seq:
        item = coding_dict.get(code, {})
        rating = f"{item['rating']:.2f}" if 'rating' in item else "N/A"
        rank = item.get('rank', 'N/A')
        org = item.get('modelOrganization', 'N/A')
        coding_rows.append(f"| {org} | {label} | `{code}` | **{rating}** | Rank {rank} |")

    markdown_content = f"""# US Model Families Performance Improvements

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
{"\n".join(text_rows)}

### 2. Coding Performance Table
Coding Elo represents performance on software engineering tasks, logic, debugging, and code generation.

| Organization | Model Family & Version | Model ID | Coding Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
{"\n".join(coding_rows)}

### 3. Key Observations on US Model Evolution
- **Convergence at the Frontier:** In early 2026, the elite tier of model performance has converged around the **1480-1500 Elo** range for Text and **1510-1560 Elo** for Coding.
- **Claude's Coding Dominance:** Anthropic's `claude-opus-4-7-thinking` holds the absolute #1 position in Coding with an Elo of **1558.99**, closely followed by `gpt-5.2-chat-latest-20260210` at **1516.39** and `gemini-3.1-pro-preview` at **1524.52**.
- **Reasoning vs. Non-Reasoning Deltas:** High-reasoning and "Thinking" versions typically add **+10 to +30 Elo** points on Text and up to **+50 Elo** points on Coding over their non-thinking counterparts (e.g., Claude 3.7 Sonnet Thinking vs Non-Thinking, Claude Opus 4.7 Thinking vs Non-Thinking).
"""
    with open("research/us_performance_improvements.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/us_performance_improvements.md")

def generate_china_price_inflation(text_data, coding_data):
    # Topic 3: China Token Price Inflation (Chinese models)
    # Alibaba (Qwen), DeepSeek, Zhipu (GLM), Moonshot (Kimi), Baidu (Ernie), MiniMax, Tencent (Hunyuan), ByteDance (Doubao), Stepfun, 01 AI
    
    cn_orgs = ['Alibaba', 'DeepSeek', 'Zhipu AI', 'Moonshot', 'Baidu', 'MiniMax', 'Tencent', 'ByteDance', 'Stepfun', '01 AI']
    
    cn_models = []
    for item in text_data + coding_data:
        org = item.get('modelOrganization', '')
        if not org:
            continue
        org_l = org.lower()
        
        # Identify if Chinese model organization
        is_cn = False
        matched_org = 'Other'
        for co in cn_orgs:
            co_l = co.lower()
            if co_l == 'alibaba' and ('alibaba' in org_l or 'qwen' in org_l):
                is_cn = True
                matched_org = 'Alibaba / Qwen'
                break
            if co_l == 'zhipu ai' and ('zhipu' in org_l or 'glm' in org_l or 'tsinghua' in org_l):
                is_cn = True
                matched_org = 'Zhipu AI / GLM'
                break
            if co_l == 'bytedance' and ('bytedance' in org_l or 'doubao' in org_l):
                is_cn = True
                matched_org = 'ByteDance / Doubao'
                break
            if co_l == '01 ai' and ('01' in org_l or 'yi' in org_l):
                is_cn = True
                matched_org = '01.AI / Yi'
                break
            if co_l in org_l:
                is_cn = True
                matched_org = co
                break
                
        if is_cn:
            name = item.get('modelDisplayName', '')
            if name not in [m['name'] for m in cn_models]:
                cn_models.append({
                    'org': matched_org,
                    'name': name,
                    'input': item.get('inputPricePerMillion'),
                    'output': item.get('outputPricePerMillion'),
                    'context': item.get('contextLength')
                })
                
    # Sort Chinese models by organization, then name
    cn_models.sort(key=lambda m: (m['org'], m['name'].lower()))
    
    # Group by org
    grouped = {}
    for m in cn_models:
        grouped.setdefault(m['org'], []).append(m)
        
    tables_md = []
    for org, models in grouped.items():
        rows = []
        for m in models:
            inp = f"${m['input']}/M" if m['input'] is not None else "N/A"
            outp = f"${m['output']}/M" if m['output'] is not None else "N/A"
            ctx = f"{m['context']:,}" if m['context'] is not None else "N/A"
            rows.append(f"| `{m['name']}` | {inp} | {outp} | {ctx} |")
            
        tables_md.append(f"""### {org} Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length |
| :--- | :--- | :--- | :--- |
{"\n".join(rows)}
""")

    markdown_content = f"""# China Token Price Inflation Analysis

**Source Citation:**
- **Text Leaderboard:** [Arena Text Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **Coding Leaderboard:** [Arena Coding Leaderboard (https://arena.ai/leaderboard/text/coding)](https://arena.ai/leaderboard/text/coding)

## Short Summary
This document explores token pricing dynamics across Chinese large language model developers. Historically, the Chinese LLM ecosystem has engaged in a vicious pricing war (the "race to the bottom" or "pricing collapse" of early 2024 led by ByteDance and Alibaba). However, the 2025-2026 data shows structural price inflation in elite models (e.g., Qwen 3.7 Max at $2.50/$7.50, Kimi K2 thinking at $1.15/$8.00) alongside highly aggressive cost-efficiency in mid-tier reasoning models (e.g., DeepSeek V3.2 at $0.252/$0.378, DeepSeek V4 Pro at $0.435/$0.87).

## Raw Relevant Excerpts & Data Tables

{"\n".join(tables_md)}

### Key Economic Insights for Chinese Models
- **Race to the Bottom vs. Premium Tiers:** While ByteDance and Alibaba initially triggered massive price drops in 2024, Alibaba has successfully created a premium pricing tier for its flagship `qwen3.7-max-preview` at **$2.50/$7.50**, representing a substantial premium for its top-5 global capabilities.
- **DeepSeek's Disruption:** DeepSeek continues to anchor the low-cost baseline of the market. Its flagship reasoning model, `deepseek-v4-pro-thinking`, is priced at an astonishingly low **$0.435/$0.87**, which is 10-15x cheaper than equivalent US frontier models (e.g., GPT-5.5, Claude Opus 4.7).
- **Thinking/Reasoning Markup:** Moonshot's `kimi-k2-thinking-turbo` is priced at **$1.15/$8.00**, representing a significant premium over their non-thinking standard versions (e.g. `kimi-k2.5-instant` at **$0.40/$1.90**), demonstrating the monetization of reasoning computation.
"""
    with open("research/china_token_price_inflation.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/china_token_price_inflation.md")

def generate_china_performance_improvements(text_data, coding_data):
    # Topic 4: China Performance Improvements (One table for Text, one table for Coding)
    # We will identify successive models from Chinese developers and capture their ratings.
    
    qwen_seq = [
        ('Qwen 1.5 (72B Chat baseline)', 'qwen1.5-72b-chat'),
        ('Qwen 2 (72B Instruct)', 'qwen2-72b-instruct'),
        ('Qwen 2.5 (72B Instruct)', 'qwen2.5-72b-instruct'),
        ('Qwen 2.5 Coder (32B)', 'qwen2.5-coder-32b-instruct'),
        ('Qwen 3 (235B Instruct)', 'qwen3-235b-a22b-instruct-2507'),
        ('Qwen 3 Max (2025-09)', 'qwen3-max-2025-09-23'),
        ('Qwen 3.5 (122B)', 'qwen3.5-122b-a10b'),
        ('Qwen 3.6 Plus', 'qwen3.6-plus'),
        ('Qwen 3.7 Max Preview (Frontier)', 'qwen3.7-max-preview')
    ]
    
    deepseek_seq = [
        ('DeepSeek LLM (67B baseline)', 'deepseek-llm-67b-chat'),
        ('DeepSeek Coder V2', 'deepseek-coder-v2'),
        ('DeepSeek R1 (Reasoning, early)', 'deepseek-r1'),
        ('DeepSeek V3 (Late 2024)', 'deepseek-v3'),
        ('DeepSeek V3.1 Thinking', 'deepseek-v3.1-thinking'),
        ('DeepSeek V3.2 Thinking', 'deepseek-v3.2-thinking'),
        ('DeepSeek V4 Flash Thinking', 'deepseek-v4-flash-thinking'),
        ('DeepSeek V4 Pro (Frontier)', 'deepseek-v4-pro')
    ]
    
    kimi_seq = [
        ('Kimi K2 (0711 baseline)', 'kimi-k2-0711-preview'),
        ('Kimi K2.5 Thinking', 'kimi-k2.5-thinking'),
        ('Kimi K2.6 (Frontier)', 'kimi-k2.6')
    ]
    
    minimax_seq = [
        ('MiniMax M1 (Baseline)', 'minimax-m1'),
        ('MiniMax M2.5', 'minimax-m2.5'),
        ('MiniMax M2.7 (Frontier)', 'minimax-m2.7')
    ]
    
    stepfun_seq = [
        ('Step 3 (Baseline)', 'step-3'),
        ('Step 3.5 Flash', 'step-3.5-flash')
    ]
    
    text_dict = {item['modelDisplayName']: item for item in text_data}
    coding_dict = {item['modelDisplayName']: item for item in coding_data}
    
    # Build text rows
    text_rows = []
    for label, code in qwen_seq + deepseek_seq + kimi_seq + minimax_seq + stepfun_seq:
        item = text_dict.get(code, {})
        rating = f"{item['rating']:.2f}" if 'rating' in item else "N/A"
        rank = item.get('rank', 'N/A')
        org = item.get('modelOrganization', 'N/A')
        text_rows.append(f"| {org} | {label} | `{code}` | **{rating}** | Rank {rank} |")
        
    # Build coding rows
    coding_rows = []
    for label, code in qwen_seq + deepseek_seq + kimi_seq + minimax_seq + stepfun_seq:
        item = coding_dict.get(code, {})
        rating = f"{item['rating']:.2f}" if 'rating' in item else "N/A"
        rank = item.get('rank', 'N/A')
        org = item.get('modelOrganization', 'N/A')
        coding_rows.append(f"| {org} | {label} | `{code}` | **{rating}** | Rank {rank} |")

    markdown_content = f"""# Chinese Model Families Performance Improvements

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
{"\n".join(text_rows)}

### 2. Chinese Models Coding Performance Table
Coding Elo represents performance on software engineering tasks, logic, debugging, and code generation.

| Organization | Model Family & Version | Model ID | Coding Elo Rating | Arena Rank |
| :--- | :--- | :--- | :--- | :--- |
{"\n".join(coding_rows)}

### 3. Key Observations on Chinese Model Evolution
- **Closing the Gap:** Chinese frontier models are now fully competitive with top-tier US models. Alibaba's `qwen3.7-max-preview` (Text Elo: **1475.21**) ranks in the absolute top-tier globally, matching OpenAI's `gpt-5.5` and Anthropic's `claude-opus-4-7`.
- **The Rise of DeepSeek:** DeepSeek has shown exceptional and steady gains, climbing over **270 Elo points** from `deepseek-llm-67b-chat` (1183.29) to `deepseek-v4-pro` (1458.66), solidifying its position as a global leader in highly cost-efficient performance.
- **Strong Coding Performance:** Alibaba's Qwen and DeepSeek have both built exceptional coding capabilities. Qwen 3.7 Max achieves **1524.61 Elo** in coding, while DeepSeek V4 Pro reaches **1503.57 Elo**, putting both ahead of many major US models (such as Gemini 3.0 Pro and GPT-4.5 Preview).
"""
    with open("research/china_performance_improvements.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/china_performance_improvements.md")

if __name__ == "__main__":
    text_d, coding_d = load_data()
    generate_us_price_inflation(text_d, coding_d)
    generate_us_performance_improvements(text_d, coding_d)
    generate_china_price_inflation(text_d, coding_d)
    generate_china_performance_improvements(text_d, coding_d)
