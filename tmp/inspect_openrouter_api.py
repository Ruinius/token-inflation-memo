import json
import os

def inspect_api_file():
    filepath = r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\120\content.md"
    if not os.path.exists(filepath):
        print("File not found")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Strip everything before the first '{'
    json_start = content.find('{')
    if json_start == -1:
        print("Could not find start of JSON '{'")
        return
        
    json_str = content[json_start:].strip()
    
    # Strip any trailing markdown wrappers
    if json_str.endswith("```"):
        json_str = json_str[:-3].strip()
        
    try:
        data = json.loads(json_str)
        print("Successfully parsed OpenRouter API data!")
        models = data.get("data", [])
        print(f"Total models in OpenRouter API: {len(models)}")
        
        # Save clean JSON
        with open("tmp/openrouter_models.json", "w", encoding="utf-8") as out:
            json.dump(models, out, indent=2)
        print("Saved clean JSON to tmp/openrouter_models.json")
        
        # Let's print the first model to see fields
        if len(models) > 0:
            print("First model keys:", list(models[0].keys()))
            print("First model:")
            print(json.dumps(models[0], indent=2))
            
    except Exception as e:
        print(f"JSON parsing failed: {e}")
        # Save head to check
        with open("tmp/openrouter_api_raw_head.txt", "w", encoding="utf-8") as out:
            out.write(json_str[:5000])

if __name__ == "__main__":
    inspect_api_file()
