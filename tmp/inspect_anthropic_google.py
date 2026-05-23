import json

def print_org_models(org_name):
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
        
    org_text = {item['modelDisplayName']: item for item in text_data if item.get('modelOrganization', '').lower() == org_name.lower()}
    org_coding = {item['modelDisplayName']: item for item in coding_data if item.get('modelOrganization', '').lower() == org_name.lower()}
    all_names = sorted(list(set(org_text.keys()) | set(org_coding.keys())))
    
    print(f"\n=========================================\nOrganization: {org_name}\n=========================================\n")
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
        print(f"  License: {item.get('license', 'N/A')}")
        print(f"  URL: {item.get('modelUrl', 'N/A')}")
        print("-" * 50)

if __name__ == "__main__":
    print_org_models("Anthropic")
    print_org_models("Google")
