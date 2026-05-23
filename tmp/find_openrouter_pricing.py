import json
import os
import re

def search_pricing():
    # Load openrouter models
    with open("tmp/openrouter_models.json", 'r', encoding='utf-8') as f:
        or_models = json.load(f)
        
    # Let's inspect unique openrouter model IDs and names
    print(f"Total OpenRouter models: {len(or_models)}")
    
    # We want to find matches for some key models that had N/A in our tables
    na_models = [
        # OpenAI
        "o1-mini", "o1-preview",
        # Qwen
        "qwen-14b-chat", "qwen1.5-110b-chat", "qwen1.5-32b-chat", "qwen1.5-72b-chat",
        "qwen2.5-max", "qwen2.5-plus-1127", "qwen3.5-flash", "qwen3.5-max-preview",
        # DeepSeek
        "deepseek-llm-67b-chat", "deepseek-v2.5", "deepseek-v2.5-1210", "deepseek-v3",
        # Ernie
        "ernie-5.0", "ernie-5.1",
        # Hunyuan
        "hunyuan-large", "hunyuan-standard", "hunyuan-t1", "hunyuan-turbo", "hunyuan-turbos",
        # Stepfun
        "step-1o", "step-2",
        # Yi
        "yi-1.5-34b", "yi-lightning"
    ]
    
    print("\n--- Searching for OpenRouter Matches ---")
    for name in na_models:
        print(f"\nSearching for: {name}")
        matches = []
        for m in or_models:
            m_id = m.get("id", "").lower()
            m_name = m.get("name", "").lower()
            # Check if name query matches id or name
            if name.lower() in m_id or name.lower() in m_name:
                matches.append(m)
                
        if len(matches) == 0:
            # Try fuzzy search, splitting by dashes
            parts = name.lower().split('-')
            if len(parts) > 1:
                # Search for all parts matching
                for m in or_models:
                    m_id = m.get("id", "").lower()
                    m_name = m.get("name", "").lower()
                    if all(p in m_id or p in m_name for p in parts if len(p) > 1):
                        if m not in matches:
                            matches.append(m)
                            
        for m in matches:
            p = m.get("pricing", {})
            prompt_p = float(p.get("prompt", 0)) * 1000000 if p.get("prompt") is not None else 0
            comp_p = float(p.get("completion", 0)) * 1000000 if p.get("completion") is not None else 0
            print(f"  Match ID: {m['id']}")
            print(f"    Name: {m['name']}")
            print(f"    Pricing: Input=${prompt_p:.4f}/M, Output=${comp_p:.4f}/M")
            print(f"    Context: {m.get('context_length', 'N/A')}")
            
if __name__ == "__main__":
    search_pricing()
