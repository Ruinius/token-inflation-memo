import re
import os
import json
import ast

def extract_next_f_push_data(filepath):
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return ""
        
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # Find all self.__next_f.push(...)
    # Note that the string inside can contain escaped quotes, newlines, etc.
    # A robust way is to find self.__next_f.push([1,"..."]) or self.__next_f.push([0,"..."])
    # We can search for self.__next_f.push( and then find matching brackets or use regex
    pattern = r'self\.__next_f\.push\(\s*(\[[^\]]+\])\s*\)'
    matches = re.findall(pattern, html, re.DOTALL)
    
    chunks = []
    for m in matches:
        try:
            # Safely evaluate JavaScript-like array representation in Python
            # e.g., [1, "string"]
            # We need to clean up backslashes and quotes if necessary, or use ast.literal_eval
            # JavaScript allows things like double escapes, let's clean it up
            # Let's write a parser using python's json or ast
            # We can use json.loads on the array if we fix common JS-to-JSON differences
            # E.g., change undefined to null, replace escaped quotes, etc.
            # But let's first try ast.literal_eval on the array string
            cleaned = m.strip()
            # replace js undefined with Python None
            cleaned = cleaned.replace("undefined", "None")
            arr = ast.literal_eval(cleaned)
            if len(arr) == 2 and isinstance(arr[1], str):
                chunks.append(arr[1])
        except Exception as e:
            # Let's try simpler regex if ast.literal_eval fails
            # Search for the string argument directly
            str_match = re.search(r'^\s*\[\s*\d+\s*,\s*"(.*)"\s*\]\s*$', m, re.DOTALL)
            if str_match:
                # Unescape string
                s = str_match.group(1)
                # Unescape double quotes and backslashes
                s = s.encode('utf-8').decode('unicode_escape')
                chunks.append(s)
            else:
                pass
                
    full_str = "".join(chunks)
    return full_str

def parse_and_extract(filepath, prefix):
    full_str = extract_next_f_push_data(filepath)
    with open(f"tmp/{prefix}_next_f_concatenated.txt", "w", encoding="utf-8") as out:
        out.write(full_str)
    print(f"Concatenated next_f for {prefix} size: {len(full_str)} characters.")
    
    # Now let's search for model info in this concatenated string
    # Let's search for:
    # 1. "initialModels"
    # 2. "ratingTable" or rankings list
    # Let's write a python script to scan the text and find lists of dictionaries.
    # For example, look for something starting with [{"id":"...
    # We can use regex to find all [{"id":"...}] or JSON arrays
    # Let's look for model declarations.
    # Models have fields like: id, organization, provider, publicName, name, displayName, prices...
    # Let's find matches for: "id":... "prices":...
    
    # Let's see if we can find model pricing and characteristics
    # We can write a search using regular expressions or find specific sub-strings.
    # Let's write a general parser that searches for JSON arrays of models
    
    # We can search for the start of initialModels:
    idx = full_str.find('"initialModels":')
    if idx != -1:
        print(f"Found 'initialModels' at character {idx}")
        # Let's extract the list. It starts with [ and ends with ]
        # We will parse matching brackets starting after '"initialModels":'
        start_list = full_str.find('[', idx)
        if start_list != -1:
            bracket_count = 0
            end_list = -1
            for i in range(start_list, len(full_str)):
                if full_str[i] == '[':
                    bracket_count += 1
                elif full_str[i] == ']':
                    bracket_count -= 1
                    if bracket_count == 0:
                        end_list = i + 1
                        break
            if end_list != -1:
                list_str = full_str[start_list:end_list]
                try:
                    # Some parts might not be fully valid JSON if there are Next.js reference tokens like $18 or $undefined
                    # Let's clean it up or try to parse
                    # We can replace reference tokens like $undefined with null, or strip them
                    # Let's save the raw string to file first
                    with open(f"tmp/{prefix}_initialModels_raw.json", "w", encoding="utf-8") as raw_out:
                        raw_out.write(list_str)
                    print(f"Saved raw initialModels string of length {len(list_str)} to tmp/{prefix}_initialModels_raw.json")
                except Exception as e:
                    print(f"Error saving initialModels: {e}")
                    
    # Let's do the same for rankings
    # Let's find "ratingTable" or "rating" arrays
    # Let's see if we can find list of model ratings
    # Let's look for "rating": or "ratingTable":
    rating_idx = full_str.find('"rating":')
    if rating_idx != -1:
        print(f"Found 'rating' at character {rating_idx}")
    
    # Let's search for all model entries with displayName and rating
    # E.g. {"modelDisplayName":"...", "rating":...}
    # Or {"id":"...", "rating":...}
    # Let's search for lists of models and their scores
    # We can write a regex to find all dictionaries with rating and modelDisplayName
    # Let's print out what we find.

if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    parse_and_extract(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\22\content.md", "text")
    parse_and_extract(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\26\content.md", "coding")
