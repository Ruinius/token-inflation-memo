import json

def print_cn_org_models():
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
        
    cn_orgs = ['Alibaba', 'DeepSeek', 'Zhipu AI', 'Moonshot', 'Baidu', 'MiniMax', 'Tencent', 'ByteDance', 'Stepfun', '01 AI']
    
    for org in cn_orgs:
        def is_match(item_org):
            if not item_org:
                return False
            item_org_l = item_org.lower()
            org_l = org.lower()
            if org_l == 'alibaba' and ('alibaba' in item_org_l or 'qwen' in item_org_l):
                return True
            if org_l == 'zhipu ai':
                return 'zhipu' in item_org_l or 'glm' in item_org_l
            if org_l == 'bytedance':
                return 'bytedance' in item_org_l or 'doubao' in item_org_l
            if org_l == '01 ai':
                return '01 ai' in item_org_l or 'yi' in item_org_l or '01.ai' in item_org_l
            return org_l in item_org_l
            
        org_text = {item['modelDisplayName']: item for item in text_data if is_match(item.get('modelOrganization', ''))}
        org_coding = {item['modelDisplayName']: item for item in coding_data if is_match(item.get('modelOrganization', ''))}
        all_names = sorted(list(set(org_text.keys()) | set(org_coding.keys())))
        
        print(f"\n=========================================\nOrganization: {org}\n=========================================\n")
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
    print_cn_org_models()
