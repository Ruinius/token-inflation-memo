import re
import os

def inspect_large_scripts(filepath, prefix):
    print(f"Inspecting {filepath}...")
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    matches = re.findall(r'<script[^>]*>(.*?)</script>', html, re.DOTALL)
    for i, s in enumerate(matches):
        if len(s) > 10000:
            print(f"Script {i}: length {len(s)}")
            print("First 300 chars:")
            print(s[:300])
            print("Last 300 chars:")
            print(s[-300:])
            print("-" * 50)
            
            # Save the script content to check
            with open(f"tmp/{prefix}_script_{i}.js", "w", encoding="utf-8") as out:
                out.write(s)

if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    inspect_large_scripts(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\22\content.md", "text")
