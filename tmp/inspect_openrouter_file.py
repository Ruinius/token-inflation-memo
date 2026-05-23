import os
import re

def inspect_openrouter(filepath):
    print(f"Inspecting {filepath}...")
    if not os.path.exists(filepath):
        print("File not found")
        return
        
    size = os.path.getsize(filepath)
    print(f"File size: {size} bytes")
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    print(f"Content length: {len(content)} characters")
    
    # Check if there are script tags with json or nextjs state
    matches = re.findall(r'<script[^>]*>(.*?)</script>', content, re.DOTALL)
    large_scripts = []
    for i, s in enumerate(matches):
        if len(s) > 10000:
            large_scripts.append((i, len(s), s[:200]))
            
    print("Large scripts:")
    for idx, length, snippet in large_scripts:
        print(f"Script {idx}: length {length}")
        print(f"  Snippet: {snippet}")
        print("-" * 50)
        
        # Save the large script contents
        with open(f"tmp/openrouter_script_{idx}.js", "w", encoding="utf-8") as out:
            out.write(content) # Wait, let's write s instead of content! Let's correct this in a second script or just edit it
            
if __name__ == "__main__":
    inspect_openrouter(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\110\content.md")
