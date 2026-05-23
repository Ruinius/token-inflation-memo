import json
import re

def inspect_initial_models(filepath):
    print(f"Inspecting {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Let's clean up common JS tokens that might make JSON parsing fail
    # In next_f push data, sometimes there are references like "$undefined" or similar.
    # If the file didn't find any reference tokens, it might just be valid JSON.
    try:
        # Let's try parsing
        data = json.loads(content)
        print(f"Successfully parsed as JSON! Total models: {len(data)}")
        
        # Let's print out the keys of the first model
        if len(data) > 0:
            print("First model keys:", list(data[0].keys()))
            print("First model data:")
            # print first model with indent
            print(json.dumps(data[0], indent=2))
            
            # Let's find organizations
            orgs = set(m.get('organization', '') for m in data)
            print(f"Organizations found ({len(orgs)}):", sorted(list(orgs)))
            
            # Save parsed JSON
            with open(filepath.replace("_raw.txt", ".json"), "w", encoding="utf-8") as out:
                json.dump(data, out, indent=2)
                
    except Exception as e:
        print(f"JSON parsing failed: {e}")
        # Let's see what's causing the failure by printing the first 1000 characters
        print("First 1000 characters of raw list:")
        print(content[:1000])

if __name__ == "__main__":
    inspect_initial_models("tmp/text_initialModels_raw.txt")
