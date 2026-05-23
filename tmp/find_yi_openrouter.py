import json

def find_yi_models():
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        models = json.load(f)
        
    print("Searching for 'yi' models...")
    count = 0
    for m in models:
        m_id = m.get("id", "").lower()
        m_name = m.get("name", "").lower()
        # Look for 'yi' as a standalone token or part of ID (like 01-ai or yi-34b or yi-lightning)
        if 'yi' in m_id or '01' in m_id or 'yi' in m_name or '01' in m_name:
            count += 1
            p = m.get("pricing", {})
            prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else 0
            comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else 0
            print(f"  ID: {m['id']} -> {m['name']} | Input: ${prompt_p:.4f}/M | Output: ${comp_p:.4f}/M")
            
    print(f"Total matched: {count}")

if __name__ == "__main__":
    find_yi_models()
