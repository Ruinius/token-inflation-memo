import json
import re
import os

def parse_html(filepath, output_name):
    print(f"Parsing {filepath}...")
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # Search for __NEXT_DATA__
    match = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', html, re.DOTALL)
    if not match:
        print("Could not find __NEXT_DATA__ script tag.")
        # Let's try searching for any script tag with large JSON
        matches = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
        large_scripts = []
        for i, s in enumerate(matches):
            if len(s) > 10000:
                large_scripts.append((i, len(s)))
        print(f"Found large scripts: {large_scripts}")
        return
        
    json_str = match.group(1)
    print(f"Found __NEXT_DATA__ JSON string of length {len(json_str)}")
    
    try:
        data = json.loads(json_str)
        # Save to file for inspection
        with open(output_name, 'w', encoding='utf-8') as out:
            json.dump(data, out, indent=2)
        print(f"Saved parsed JSON to {output_name}")
        
        # Let's check structure
        print("Keys at root level:")
        print(list(data.keys()))
    except Exception as e:
        print(f"Error parsing JSON: {e}")

if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    parse_html(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\22\content.md", r"tmp\text_leaderboard.json")
    parse_html(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\26\content.md", r"tmp\coding_leaderboard.json")
