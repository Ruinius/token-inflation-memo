import json

def find_openai_or():
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        models = json.load(f)
        
    print("Searching for OpenAI o1 / o3 models...")
    count = 0
    for m in models:
        m_id = m.get("id", "").lower()
        m_name = m.get("name", "").lower()
        if 'openai/o' in m_id or 'o1-' in m_id or 'o3-' in m_id or ('openai' in m_id and ('o1' in m_id or 'o3' in m_id)):
            count += 1
            p = m.get("pricing", {})
            prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else 0
            comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else 0
            print(f"  ID: {m['id']} -> {m['name']} | Input: ${prompt_p:.4f}/M | Output: ${comp_p:.4f}/M")
            
    print(f"Total matched: {count}")

if __name__ == "__main__":
    find_openai_or()
