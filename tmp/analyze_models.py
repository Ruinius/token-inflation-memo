import json
import os

def analyze_ratings(text_filepath, coding_filepath):
    print("Loading data...")
    with open(text_filepath, 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open(coding_filepath, 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
        
    print(f"Total Text models: {len(text_data)}")
    print(f"Total Coding models: {len(coding_data)}")
    
    # Let's group models by organization
    us_orgs = ['OpenAI', 'Anthropic', 'Google']
    cn_orgs = ['Alibaba', 'DeepSeek', 'Zhipu AI', 'Moonshot', 'Baidu', 'MiniMax', 'Tencent', 'ByteDance', 'Stepfun', 'Sensetime', '01 AI', 'Tsinghua']
    
    print("\n--- US Model Families ---")
    for org in us_orgs:
        print(f"\nOrganization: {org}")
        print(f"{'Model Name':<45} | {'Rating (Text)':<13} | {'Rating (Coding)':<15} | {'Input ($/M)':<12} | {'Output ($/M)':<13} | {'Context':<8}")
        print("-" * 125)
        
        org_text_models = {item['modelDisplayName']: item for item in text_data if item.get('modelOrganization', '').lower() == org.lower()}
        org_coding_models = {item['modelDisplayName']: item for item in coding_data if item.get('modelOrganization', '').lower() == org.lower()}
        
        all_names = sorted(list(set(org_text_models.keys()) | set(org_coding_models.keys())))
        
        for name in all_names:
            t_item = org_text_models.get(name, {})
            c_item = org_coding_models.get(name, {})
            
            t_rating = f"{t_item.get('rating', 0):.2f}" if 'rating' in t_item else "N/A"
            c_rating = f"{c_item.get('rating', 0):.2f}" if 'rating' in c_item else "N/A"
            
            item = t_item if t_item else c_item
            in_p = item.get('inputPricePerMillion', 'N/A')
            out_p = item.get('outputPricePerMillion', 'N/A')
            ctx = item.get('contextLength', 'N/A')
            
            in_p_str = f"${in_p}" if in_p is not None else "Free" if in_p == 0 else "N/A"
            out_p_str = f"${out_p}" if out_p is not None else "Free" if out_p == 0 else "N/A"
            ctx_str = str(ctx) if ctx is not None else "N/A"
            
            print(f"{name:<45} | {t_rating:<13} | {c_rating:<15} | {in_p_str:<12} | {out_p_str:<13} | {ctx_str:<8}")

    print("\n--- Chinese Model Families ---")
    for org in cn_orgs:
        print(f"\nOrganization: {org}")
        print(f"{'Model Name':<45} | {'Rating (Text)':<13} | {'Rating (Coding)':<15} | {'Input ($/M)':<12} | {'Output ($/M)':<13} | {'Context':<8}")
        print("-" * 125)
        
        def is_match(item_org):
            if not item_org:
                return False
            item_org_l = item_org.lower()
            org_l = org.lower()
            if org_l == 'alibaba' and ('alibaba' in item_org_l or 'qwen' in item_org_l):
                return True
            if org_l == 'zhipu ai' or org_l == 'tsinghua':
                return 'zhipu' in item_org_l or 'glm' in item_org_l or 'tsinghua' in item_org_l
            if org_l == 'bytedance':
                return 'bytedance' in item_org_l or 'doubao' in item_org_l
            if org_l == '01 ai':
                return '01 ai' in item_org_l or 'yi' in item_org_l or '01.ai' in item_org_l
            return org_l in item_org_l
            
        org_text_models = {item['modelDisplayName']: item for item in text_data if is_match(item.get('modelOrganization', ''))}
        org_coding_models = {item['modelDisplayName']: item for item in coding_data if is_match(item.get('modelOrganization', ''))}
        
        all_names = sorted(list(set(org_text_models.keys()) | set(org_coding_models.keys())))
        
        for name in all_names:
            t_item = org_text_models.get(name, {})
            c_item = org_coding_models.get(name, {})
            
            t_rating = f"{t_item.get('rating', 0):.2f}" if 'rating' in t_item else "N/A"
            c_rating = f"{c_item.get('rating', 0):.2f}" if 'rating' in c_item else "N/A"
            
            item = t_item if t_item else c_item
            in_p = item.get('inputPricePerMillion', 'N/A')
            out_p = item.get('outputPricePerMillion', 'N/A')
            ctx = item.get('contextLength', 'N/A')
            
            in_p_str = f"${in_p}" if in_p is not None else "Free" if in_p == 0 else "N/A"
            out_p_str = f"${out_p}" if out_p is not None else "Free" if out_p == 0 else "N/A"
            ctx_str = str(ctx) if ctx is not None else "N/A"
            
            print(f"{name:<45} | {t_rating:<13} | {c_rating:<15} | {in_p_str:<12} | {out_p_str:<13} | {ctx_str:<8}")

if __name__ == "__main__":
    analyze_ratings("tmp/text_ratings_actual.json", "tmp/coding_ratings_actual.json")
