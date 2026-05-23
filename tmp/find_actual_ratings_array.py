import re
import json
import os

def find_actual_ratings(filepath, prefix):
    print(f"Finding actual ratings from {filepath}...")
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Let's search for "modelDisplayName" and look for the surrounding array.
    # We want to find the first occurrence where it's part of a list of models with ranks.
    # The rating objects are of the form:
    # {"rank":..., "modelDisplayName":..., "rating":...}
    # Let's find all occurrences of "modelDisplayName"
    matches = [m.start() for m in re.finditer(r'"modelDisplayName"', content)]
    print(f"Found {len(matches)} occurrences of 'modelDisplayName'")
    
    # Let's print out the context of the first 3 matches
    for idx, pos in enumerate(matches[:3]):
        print(f"Match {idx} at position {pos}:")
        print(content[pos-100:pos+300])
        print("-" * 50)
        
    # Let's find a match that seems to be inside the big array of ratings.
    # The big array of ratings should have a lot of items.
    # Let's search for a match that is preceded by '[{' or '},{' and trace matching brackets.
    # Let's try to trace the array starting from the '[' of the big array.
    # The big array should contain many objects.
    # Let's find the first pos that contains '"rank":' nearby and has '"inputPricePerMillion"'
    # We can write a script to find the longest JSON-parseable array that contains "modelDisplayName".
    
    # Let's find all '[' positions in the file
    all_bracket_starts = [m.start() for m in re.finditer(r'\[', content)]
    print(f"Found {len(all_bracket_starts)} bracket starts")
    
    # We want to find the bracket start that yields the largest parsed JSON array containing "modelDisplayName"
    best_array = None
    best_len = 0
    best_start = -1
    best_end = -1
    
    # We can filter the bracket starts to those that are followed by "{"
    candidate_starts = []
    for b in all_bracket_starts:
        # Let's see if the next non-whitespace char is '{'
        sub = content[b:b+10].strip()
        if len(sub) > 1 and sub[1] == '{':
            candidate_starts.append(b)
            
    print(f"Found {len(candidate_starts)} candidate array starts (followed by '{{')")
    
    for b in candidate_starts[:100]: # Check first 100 candidate starts
        # Find matching ']'
        bracket_count = 0
        end_list = -1
        for i in range(b, len(content)):
            if content[i] == '[':
                bracket_count += 1
            elif content[i] == ']':
                bracket_count -= 1
                if bracket_count == 0:
                    end_list = i + 1
                    break
        if end_list != -1:
            array_str = content[b:end_list]
            if "modelDisplayName" in array_str and len(array_str) > best_len:
                # Try parsing it
                try:
                    cleaned_str = array_str.replace("undefined", "null")
                    data = json.loads(cleaned_str)
                    if isinstance(data, list) and len(data) > 0 and isinstance(data[0], dict) and "modelDisplayName" in data[0]:
                        best_array = data
                        best_len = len(array_str)
                        best_start = b
                        best_end = end_list
                        print(f"New best array found at {b} to {end_list} of length {len(array_str)} with {len(data)} items!")
                except Exception as e:
                    pass
                    
    if best_array:
        print(f"SUCCESS! Found ratings array for {prefix} with {len(best_array)} items!")
        output_file = f"tmp/{prefix}_ratings_actual.json"
        with open(output_file, "w", encoding="utf-8") as out:
            json.dump(best_array, out, indent=2)
        print(f"Saved parsed actual ratings to {output_file}")
    else:
        print("Could not find ratings array.")

if __name__ == "__main__":
    find_actual_ratings("tmp/text_concatenated.txt", "text")
    find_actual_ratings("tmp/coding_concatenated.txt", "coding")
