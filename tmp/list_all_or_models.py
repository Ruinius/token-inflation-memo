import json

def list_all_or_models():
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        models = json.load(f)
        
    keywords = ['openai', 'anthropic', 'google', 'qwen', 'deepseek', 'ernie', 'baidu', 'yi', 'hunyuan', 'tencent', 'step', 'minimax', 'bytedance', 'doubao', '01']
    
    matched = []
    for m in models:
        m_id = m.get("id", "").lower()
        m_name = m.get("name", "").lower()
        if any(kw in m_id or kw in m_name for kw in keywords):
            matched.append(m)
            
    print(f"Total matched OpenRouter models: {len(matched)}")
    
    # Save list to text file
    with open("tmp/openrouter_matched_models.txt", "w", encoding="utf-8") as out:
        for m in sorted(matched, key=lambda x: x['id']):
            p = m.get("pricing", {})
            prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else 0
            comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else 0
            out.write(f"ID: {m['id']}\n")
            out.write(f"  Name: {m['name']}\n")
            out.write(f"  Pricing: Input=${prompt_p:.4f}/M, Output=${comp_p:.4f}/M\n")
            out.write(f"  Context: {m.get('context_length', 'N/A')}\n")
            out.write("-" * 50 + "\n")
            
    print("Saved all matched models to tmp/openrouter_matched_models.txt")

if __name__ == "__main__":
    list_all_or_models()
