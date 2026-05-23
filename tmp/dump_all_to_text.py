import json
import os

def dump_data():
    with open("tmp/text_ratings_actual.json", 'r', encoding='utf-8') as f:
        text_data = json.load(f)
    with open("tmp/coding_ratings_actual.json", 'r', encoding='utf-8') as f:
        coding_data = json.load(f)
        
    us_orgs = ['OpenAI', 'Anthropic', 'Google']
    cn_orgs = ['Alibaba', 'DeepSeek', 'Zhipu AI', 'Moonshot', 'Baidu', 'MiniMax', 'Tencent', 'ByteDance', 'Stepfun', 'Sensetime', '01 AI', 'Tsinghua']
    
    # We will compile lists of models
    with open("tmp/all_us_models.txt", "w", encoding="utf-8") as f_us:
        for org in us_orgs:
            f_us.write(f"\n=========================================\nOrganization: {org}\n=========================================\n")
            
            org_text = {item['modelDisplayName']: item for item in text_data if item.get('modelOrganization', '').lower() == org.lower()}
            org_coding = {item['modelDisplayName']: item for item in coding_data if item.get('modelOrganization', '').lower() == org.lower()}
            all_names = sorted(list(set(org_text.keys()) | set(org_coding.keys())))
            
            for name in all_names:
                t_item = org_text.get(name, {})
                c_item = org_coding.get(name, {})
                
                t_rating = t_item.get('rating', 'N/A')
                t_rank = t_item.get('rank', 'N/A')
                c_rating = c_item.get('rating', 'N/A')
                c_rank = c_item.get('rank', 'N/A')
                
                item = t_item if t_item else c_item
                in_p = item.get('inputPricePerMillion', 'N/A')
                out_p = item.get('outputPricePerMillion', 'N/A')
                ctx = item.get('contextLength', 'N/A')
                url = item.get('modelUrl', 'N/A')
                lic = item.get('license', 'N/A')
                
                f_us.write(f"Model: {name}\n")
                f_us.write(f"  Text rating: {t_rating} (Rank {t_rank})\n")
                f_us.write(f"  Coding rating: {c_rating} (Rank {c_rank})\n")
                f_us.write(f"  Input Price per Million: ${in_p}\n")
                f_us.write(f"  Output Price per Million: ${out_p}\n")
                f_us.write(f"  Context Length: {ctx}\n")
                f_us.write(f"  URL: {url}\n")
                f_us.write(f"  License: {lic}\n")
                f_us.write("-" * 50 + "\n")
                
    with open("tmp/all_cn_models.txt", "w", encoding="utf-8") as f_cn:
        for org in cn_orgs:
            f_cn.write(f"\n=========================================\nOrganization: {org}\n=========================================\n")
            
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
                
            org_text = {item['modelDisplayName']: item for item in text_data if is_match(item.get('modelOrganization', ''))}
            org_coding = {item['modelDisplayName']: item for item in coding_data if is_match(item.get('modelOrganization', ''))}
            all_names = sorted(list(set(org_text.keys()) | set(org_coding.keys())))
            
            for name in all_names:
                t_item = org_text.get(name, {})
                c_item = org_coding.get(name, {})
                
                t_rating = t_item.get('rating', 'N/A')
                t_rank = t_item.get('rank', 'N/A')
                c_rating = c_item.get('rating', 'N/A')
                c_rank = c_item.get('rank', 'N/A')
                
                item = t_item if t_item else c_item
                in_p = item.get('inputPricePerMillion', 'N/A')
                out_p = item.get('outputPricePerMillion', 'N/A')
                ctx = item.get('contextLength', 'N/A')
                url = item.get('modelUrl', 'N/A')
                lic = item.get('license', 'N/A')
                
                f_cn.write(f"Model: {name}\n")
                f_cn.write(f"  Text rating: {t_rating} (Rank {t_rank})\n")
                f_cn.write(f"  Coding rating: {c_rating} (Rank {c_rank})\n")
                f_cn.write(f"  Input Price per Million: ${in_p}\n")
                f_cn.write(f"  Output Price per Million: ${out_p}\n")
                f_cn.write(f"  Context Length: {ctx}\n")
                f_cn.write(f"  URL: {url}\n")
                f_cn.write(f"  License: {lic}\n")
                f_cn.write("-" * 50 + "\n")

    print("Successfully dumped all data to tmp/all_us_models.txt and tmp/all_cn_models.txt")

if __name__ == "__main__":
    dump_data()
