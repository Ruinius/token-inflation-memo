import json

def find_specifics():
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        models = json.load(f)
        
    orgs = ['ernie', 'baidu', 'glm', 'zhipu', 'doubao', 'bytedance', 'hunyuan', 'tencent', 'stepfun', 'minimax', 'yi-', '01.ai']
    for org in orgs:
        matches = [m for m in models if org in m.get('id', '').lower() or org in m.get('name', '').lower()]
        print(f"Keyword '{org}': {len(matches)} matches")
        for m in matches:
            p = m.get("pricing", {})
            prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else 0
            comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else 0
            print(f"  ID: {m['id']} -> {m['name']} | Input: ${prompt_p:.4f}/M | Output: ${comp_p:.4f}/M")

if __name__ == "__main__":
    find_specifics()
