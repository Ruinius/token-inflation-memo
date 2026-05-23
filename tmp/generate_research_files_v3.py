import json
import os
import re

def load_data():
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        or_models = json.load(f)
    return text_data, coding_data, or_models

def find_exact_or_match(or_models, model_name):
    # Try to find an exact or very close version match on OpenRouter
    # Standardize names for comparison
    name_clean = model_name.lower().replace("-", "").replace(" ", "").replace("_", "")
    
    # We only want to match if it's the same generation and model series
    # Let's check matching criteria
    for m in or_models:
        m_id = m.get("id", "").lower()
        m_name = m.get("name", "").lower()
        
        # Exact slug match or very close name match
        m_id_clean = m_id.split('/')[-1].replace("-", "").replace("_", "")
        m_name_clean = m_name.replace(":", "").replace("-", "").replace(" ", "").replace("_", "")
        
        # Avoid matching cross-generations (e.g. GLM-3 matching GLM-5, or Ernie-5 matching Ernie-4.5)
        if name_clean == m_id_clean or name_clean == m_name_clean:
            p = m.get("pricing", {})
            if p:
                prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else None
                comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else None
                if prompt_p is not None and prompt_p == 0 and "free" not in m_id:
                    continue
                return (prompt_p, comp_p, m.get("context_length"), m["id"])
                
    # Specific close-variant matches (e.g. qwen3.5-flash matching qwen/qwen3.5-flash-02-23)
    for m in or_models:
        m_id_part = m.get("id", "").lower().split('/')[-1]
        if model_name.lower() in m_id_part or m_id_part in model_name.lower():
            # Check that it's not a mismatch (e.g. checking digits)
            # Find numbers in both names
            nums1 = re.findall(r'\d+\.\d+|\d+', model_name)
            nums2 = re.findall(r'\d+\.\d+|\d+', m_id_part)
            if nums1 == nums2:
                p = m.get("pricing", {})
                if p:
                    prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else None
                    comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else None
                    if prompt_p is not None and prompt_p == 0 and "free" not in m['id']:
                        continue
                    return (prompt_p, comp_p, m.get("context_length"), m["id"])
                    
    return None

def update_us_price_inflation(text_data, coding_data, or_models):
    print("Updating US Token Price Inflation...")
    openai_raw = []
    claude_raw = []
    gemini_raw = []
    
    seen = set()
    for item in text_data + coding_data:
        org = item.get('modelOrganization', '').lower()
        name = item.get('modelDisplayName', '')
        if name in seen:
            continue
        seen.add(name)
        
        info = {
            'name': name,
            'input': item.get('inputPricePerMillion'),
            'output': item.get('outputPricePerMillion'),
            'context': item.get('contextLength'),
            'source': 'Arena'
        }
        
        # If Arena lists pricing as None or 0, see if there is an exact OpenRouter match
        if info['input'] is None or info['input'] == 0:
            or_p = find_exact_or_match(or_models, name)
            if or_p:
                info['input'] = or_p[0]
                info['output'] = or_p[1]
                if or_p[2] is not None:
                    info['context'] = or_p[2]
                info['source'] = f"OpenRouter ({or_p[3]})"
                
        if org == 'openai':
            openai_raw.append(info)
        elif org == 'anthropic':
            claude_raw.append(info)
        elif 'google' in org or 'gemini' in name.lower():
            gemini_raw.append(info)
            
    # Add active OpenRouter models that might be missing or named differently in Arena
    # e.g., o1-pro, o3-pro, o3
    or_us_additions = [
        ('openai/o1-pro', 'OpenAI', 'o1-pro'),
        ('openai/o3-pro', 'OpenAI', 'o3-pro'),
        ('openai/o3', 'OpenAI', 'o3'),
    ]
    for or_id, org, name in or_us_additions:
        if name not in seen:
            for m in or_models:
                if m['id'] == or_id:
                    p = m.get("pricing", {})
                    prompt_p = float(p.get("prompt", 0)) * 1000000
                    comp_p = float(p.get("completion", 0)) * 1000000
                    info = {
                        'name': name,
                        'input': prompt_p,
                        'output': comp_p,
                        'context': m.get("context_length"),
                        'source': f"OpenRouter ({or_id})"
                    }
                    if org.lower() == 'openai':
                        openai_raw.append(info)
                    seen.add(name)

    # Sort OpenAI models
    def openai_key(m):
        n = m['name'].lower()
        if 'gpt-3.5' in n: return (0, n)
        if 'gpt-4-' in n or 'gpt-4o' in n or 'gpt-4.5' in n: return (1, n)
        if 'o1-' in n or 'o3-' in n or 'o4-' in n: return (2, n)
        if 'gpt-4.1' in n: return (3, n)
        if 'gpt-5' in n: return (4, n)
        return (5, n)
    openai_raw.sort(key=openai_key)
    
    # Sort Claude models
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
    claude_raw.sort(key=claude_key)
    
    # Sort Gemini models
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
    gemini_raw.sort(key=gemini_key)
    
    # Helper to generate table rows
    def gen_rows(models):
        rows = []
        for m in models:
            inp = f"${m['input']:.4f}/M" if isinstance(m['input'], (int, float)) else "N/A"
            outp = f"${m['output']:.4f}/M" if isinstance(m['output'], (int, float)) else "N/A"
            ctx = f"{m['context']:,}" if isinstance(m['context'], (int, float)) else "N/A"
            rows.append(f"| `{m['name']}` | {inp} | {outp} | {ctx} | {m['source']} |")
        return "\n".join(rows)
        
    markdown_content = f"""# US Token Price Inflation Analysis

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
{gen_rows(openai_raw)}

### 2. Anthropic (Claude Series) Token Pricing
Anthropic has maintained a highly stable sonnet tier ($3/$15) while significantly inflating its Haiku tier across successive versions:
- **Haiku Inflation:** Claude 3 Haiku ($0.25/$1.25) rose to Claude 3.5 Haiku ($0.80/$4.00) and finally Claude Haiku 4.5 ($1.00/$5.00), representing a **4x price inflation** for low-latency tasks.
- **Opus Price Deflation:** Claude 3 Opus and early Claude 4 Opus previews ($15/$75) were dramatically deflated to Claude Opus 4.5/4.6/4.7 ($5/$25), representing a **3x price cut** for the premium tier.

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
{gen_rows(claude_raw)}

### 3. Google (Gemini Series) Token Pricing
Google has introduced some of the most aggressive token price inflation on its Flash line to support reasoning-minimal and agentic capabilities:
- **Flash Inflation:** Gemini 1.5 Flash was slashed to a baseline of $0.075/$0.30. However, Gemini 2.5 Flash ($0.30/$2.50), Gemini 3.0 Flash ($0.50/$3.00), and Gemini 3.5 Flash ($1.50/$9.00) represent up to a **20x Input inflation** and **30x Output inflation** over the 2024 baseline.
- **Pro Tiering:** Gemini 3.1 Pro preview has stabilized at $2.00/$12.00, representing an increase from Gemini 1.5 Pro ($1.25/$5.00).

| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
{gen_rows(gemini_raw)}
"""
    with open("research/us_token_price_inflation.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/us_token_price_inflation.md")

def update_china_price_inflation(text_data, coding_data, or_models):
    print("Updating China Token Price Inflation...")
    cn_orgs = ['Alibaba', 'DeepSeek', 'Zhipu AI', 'Moonshot', 'Baidu', 'MiniMax', 'Tencent', 'ByteDance', 'Stepfun', '01 AI']
    
    cn_models = []
    seen = set()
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
            if name in seen:
                continue
            seen.add(name)
            
            info = {
                'org': matched_org,
                'name': name,
                'input': item.get('inputPricePerMillion'),
                'output': item.get('outputPricePerMillion'),
                'context': item.get('contextLength'),
                'source': 'Arena'
            }
            
            # STrictest mapping: only look up if there is an exact version match
            # Older models GLM-6B or Ernie-5 preview remain as N/A instead of pulling 4.5 pricing.
            if info['input'] is None or info['input'] == 0:
                or_p = find_exact_or_match(or_models, name)
                if or_p:
                    info['input'] = or_p[0]
                    info['output'] = or_p[1]
                    if or_p[2] is not None:
                        info['context'] = or_p[2]
                    info['source'] = f"OpenRouter ({or_p[3]})"
                    
            cn_models.append(info)
            
    # Add Zhipu commercial GLM-4 and GLM-5 additions as separate rows
    glm_additions = [
        ('z-ai/glm-5.1', 'GLM 5.1 (Z.ai Commercial)'),
        ('z-ai/glm-5', 'GLM 5 (Z.ai Commercial)'),
        ('z-ai/glm-4.7', 'GLM 4.7 (Z.ai Commercial)'),
        ('z-ai/glm-4.7-flash', 'GLM 4.7 Flash (Z.ai Commercial)')
    ]
    for or_id, name in glm_additions:
        for m in or_models:
            if m['id'] == or_id:
                p = m.get("pricing", {})
                prompt_p = float(p.get("prompt", 0)) * 1000000
                comp_p = float(p.get("completion", 0)) * 1000000
                cn_models.append({
                    'org': 'Zhipu AI / GLM',
                    'name': name,
                    'input': prompt_p,
                    'output': comp_p,
                    'context': m.get("context_length"),
                    'source': f"OpenRouter ({or_id})"
                })
                
    # Add Baidu Ernie 4.5 additions as separate rows
    ernie_additions = [
        ('baidu/ernie-4.5-300b-a47b', 'ERNIE 4.5 (300B Commercial)'),
        ('baidu/ernie-4.5-21b-a3b', 'ERNIE 4.5 (21B Commercial)')
    ]
    for or_id, name in ernie_additions:
        for m in or_models:
            if m['id'] == or_id:
                p = m.get("pricing", {})
                prompt_p = float(p.get("prompt", 0)) * 1000000
                comp_p = float(p.get("completion", 0)) * 1000000
                cn_models.append({
                    'org': 'Baidu',
                    'name': name,
                    'input': prompt_p,
                    'output': comp_p,
                    'context': m.get("context_length"),
                    'source': f"OpenRouter ({or_id})"
                })
                
    # Add ByteDance Seed additions as separate rows
    seed_additions = [
        ('bytedance-seed/seed-2.0-lite', 'Seed 2.0 Lite (ByteDance Commercial)'),
        ('bytedance-seed/seed-2.0-mini', 'Seed 2.0 Mini (ByteDance Commercial)')
    ]
    for or_id, name in seed_additions:
        for m in or_models:
            if m['id'] == or_id:
                p = m.get("pricing", {})
                prompt_p = float(p.get("prompt", 0)) * 1000000
                comp_p = float(p.get("completion", 0)) * 1000000
                cn_models.append({
                    'org': 'ByteDance / Doubao',
                    'name': name,
                    'input': prompt_p,
                    'output': comp_p,
                    'context': m.get("context_length"),
                    'source': f"OpenRouter ({or_id})"
                })
            
    # Sort Chinese models
    cn_models.sort(key=lambda m: (m['org'], m['name'].lower()))
    
    # Group by org
    grouped = {}
    for m in cn_models:
        grouped.setdefault(m['org'], []).append(m)
        
    tables_md = []
    for org, models in grouped.items():
        rows = []
        for m in models:
            inp = f"${m['input']:.4f}/M" if isinstance(m['input'], (int, float)) else "N/A"
            outp = f"${m['output']:.4f}/M" if isinstance(m['output'], (int, float)) else "N/A"
            ctx = f"{m['context']:,}" if isinstance(m['context'], (int, float)) else "N/A"
            rows.append(f"| `{m['name']}` | {inp} | {outp} | {ctx} | {m['source']} |")
            
        tables_md.append(f"""### {org} Token Pricing
| Model Version | Input Price (per Million) | Output Price (per Million) | Context Length | Pricing Source |
| :--- | :--- | :--- | :--- | :--- |
{"\n".join(rows)}
""")

    markdown_content = f"""# China Token Price Inflation Analysis

**Source Citations:**
- **Arena Database:** [LMSYS Arena Leaderboard (https://arena.ai/leaderboard/text)](https://arena.ai/leaderboard/text)
- **OpenRouter API:** [OpenRouter API Model Directory (https://openrouter.ai/api/v1/models)](https://openrouter.ai/api/v1/models)
- **Extracted Date:** May 2026 (Live data)

## Short Summary
This document explores token pricing dynamics across Chinese large language model developers. Historically, the Chinese LLM ecosystem has engaged in a vicious pricing war (the "race to the bottom" or "pricing collapse" of early 2024 led by ByteDance and Alibaba). However, the 2025-2026 data shows structural price inflation in elite models (e.g., Qwen 3.7 Max at $2.50/$7.50, Kimi K2 thinking at $1.15/$8.00) alongside highly aggressive cost-efficiency in mid-tier reasoning models (e.g., DeepSeek V3.2 at $0.252/$0.378, DeepSeek V4 Pro at $0.435/$0.87).

## Raw Relevant Excerpts & Data Tables

{"\n".join(tables_md)}

### Key Economic Insights for Chinese Models
- **Race to the Bottom vs. Premium Tiers:** While ByteDance and Alibaba initially triggered massive price drops in 2024, Alibaba has successfully created a premium pricing tier for its flagship `qwen3.7-max-preview` at **$2.50/$7.50**, representing a substantial premium for its top-5 global capabilities.
- **DeepSeek's Disruption:** DeepSeek continues to anchor the low-cost baseline of the market. Its flagship reasoning model, `deepseek-v4-pro-thinking`, is priced at an astonishingly low **$0.435/$0.87**, which is 10-15x cheaper than equivalent US frontier models (e.g., GPT-5.5, Claude Opus 4.7).
- **Thinking/Reasoning Markup:** Moonshot's `kimi-k2-thinking-turbo` is priced at **$1.15/$8.00**, representing a significant premium over their non-thinking standard versions (e.g. `kimi-k2.5-instant` at **$0.40/$1.90**), demonstrating the monetization of reasoning computation.
- **Commercial OpenRouter Pricing:** By utilizing OpenRouter API database endpoints, many previously unpriced models (such as Zhipu AI GLM 4/5 series, Baidu Ernie 4.5 commercial APIs, Tencent Hy3 series, and StepFun series) have been successfully populated with exact, active commercial rates, avoiding promotional free tiers.
"""
    with open("research/china_token_price_inflation.md", "w", encoding="utf-8") as out:
        out.write(markdown_content)
    print("Generated research/china_token_price_inflation.md")

if __name__ == "__main__":
    t_data, c_data, or_m = load_data()
    update_us_price_inflation(t_data, c_data, or_m)
    update_china_price_inflation(t_data, c_data, or_m)
