import json

def print_anthropic_models():
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
        
    org_text = {item['modelDisplayName']: item for item in text_data if item.get('modelOrganization', '').lower() == 'anthropic'}
    org_coding = {item['modelDisplayName']: item for item in coding_data if item.get('modelOrganization', '').lower() == 'anthropic'}
    all_names = sorted(list(set(org_text.keys()) | set(org_coding.keys())))
    
    print("\n=========================================\nOrganization: Anthropic\n=========================================\n")
    for name in all_names:
        t_item = org_text.get(name, {})
        c_item = org_coding.get(name, {})
        
        t_rating = t_item.get('rating', 'N/A')
        c_rating = c_item.get('rating', 'N/A')
        
        item = t_item if t_item else c_item
        in_p = item.get('inputPricePerMillion', 'N/A')
        out_p = item.get('outputPricePerMillion', 'N/A')
        ctx = item.get('contextLength', 'N/A')
        
        t_rating_str = f"{t_rating:.2f}" if isinstance(t_rating, (int, float)) else "N/A"
        c_rating_str = f"{c_rating:.2f}" if isinstance(c_rating, (int, float)) else "N/A"
        
        print(f"Model: {name}")
        print(f"  Ratings: Text={t_rating_str}, Coding={c_rating_str}")
        print(f"  Pricing: Input=${in_p}/M, Output=${out_p}/M")
        print(f"  Context: {ctx}")
        print("-" * 50)

if __name__ == "__main__":
    print_anthropic_models()
