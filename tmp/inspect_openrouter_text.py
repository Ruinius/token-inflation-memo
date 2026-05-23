import re

def search_keywords():
    filepath = r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\110\content.md"
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    print("Total length:", len(html))
    
    # Check if there are matches for Ernie, glm, yi, etc.
    keywords = ["ernie", "doubao", "qwen", "glm", "yi-", "deepseek"]
    for kw in keywords:
        matches = [m.start() for m in re.finditer(kw, html, re.IGNORECASE)]
        print(f"Keyword '{kw}': {len(matches)} occurrences")
        if len(matches) > 0:
            print("First match snippet:")
            start = max(0, matches[0] - 100)
            end = min(len(html), matches[0] + 300)
            print(html[start:end])
            print("=" * 50)

if __name__ == "__main__":
    search_keywords()
