import re
import json
import os

def extract_ratings_array(filepath, prefix):
    print(f"Extracting ratings from {filepath}...")
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # We want to find the large list of rating objects
    # It contains "modelDisplayName" and "rating"
    # Let's search for the first occurrence of `{"rank":` or `"ratingTable":` or similar.
    # Actually, let's search for `[{"rank":` which would be the start of the array.
    # Or search for `"rank":` and then trace backwards to the opening `[`
    
    start_pos = -1
    # Find all occurrences of "rank":1,
    # and see if we can find the list start
    matches = [m.start() for m in re.finditer(r'"rank":\s*\d+', content)]
    print(f"Found {len(matches)} occurrences of 'rank':")
    
    # Let's trace backwards from the first occurrence to find the start of the array '['
    if len(matches) > 0:
        first_match = matches[0]
        # Look backwards for '['
        array_start = content.rfind('[', 0, first_match)
        if array_start != -1:
            print(f"Found potential array start '[' at {array_start}")
            # Parenthesis balancing for '[' and ']'
            bracket_count = 0
            array_end = -1
            for i in range(array_start, len(content)):
                if content[i] == '[':
                    bracket_count += 1
                elif content[i] == ']':
                    bracket_count -= 1
                    if bracket_count == 0:
                        array_end = i + 1
                        break
            if array_end != -1:
                array_str = content[array_start:array_end]
                print(f"Extracted array of length {len(array_str)}")
                
                # Let's try parsing this array
                try:
                    # Replace JS undefined with null
                    cleaned_str = array_str.replace("undefined", "null")
                    ratings_data = json.loads(cleaned_str)
                    print(f"Successfully parsed ratings array! Total items: {len(ratings_data)}")
                    
                    # Save the parsed JSON
                    output_file = f"tmp/{prefix}_ratings.json"
                    with open(output_file, "w", encoding="utf-8") as out:
                        json.dump(ratings_data, out, indent=2)
                    print(f"Saved parsed ratings to {output_file}")
                    
                    # Print first 3 items to verify
                    print("First 3 items:")
                    for item in ratings_data[:3]:
                        print(json.dumps(item, indent=2))
                        
                    return ratings_data
                except Exception as e:
                    print(f"Failed to parse balanced bracket array: {e}")
                    # Let's write the raw string to file to see why it failed
                    with open(f"tmp/{prefix}_ratings_failed.txt", "w", encoding="utf-8") as out:
                        out.write(array_str)
                    print("Saved failed array string to tmp")
            else:
                print("Could not find matching bracket ']' for array")
        else:
            print("Could not find '[' before first 'rank' match")
            
    # Alternative: search for all individual objects matching `{[^}]+"modelDisplayName"[^}]+}`
    # and combine them
    print("Trying alternative regex search...")
    # Matches a JSON object containing "modelDisplayName" and "rating"
    # We can match `{"rank":\d+,"rankUpper":.*?}`
    # Let's look for rating objects
    objs = []
    # Using regex to find individual objects
    pattern = r'\{"rank":\s*\d+\s*,[^\}]*"modelDisplayName"\s*:[^\}]*\}'
    matches = re.finditer(pattern, content)
    for m in matches:
        obj_str = m.group(0)
        try:
            cleaned_str = obj_str.replace("undefined", "null")
            obj = json.loads(cleaned_str)
            objs.append(obj)
        except Exception as e:
            pass
            
    print(f"Found {len(objs)} individual rating objects via regex.")
    if len(objs) > 0:
        output_file = f"tmp/{prefix}_ratings_regex.json"
        with open(output_file, "w", encoding="utf-8") as out:
            json.dump(objs, out, indent=2)
        print(f"Saved regex ratings to {output_file}")
        return objs

if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    extract_ratings_array("tmp/text_concatenated.txt", "text")
    extract_ratings_array("tmp/coding_concatenated.txt", "coding")
