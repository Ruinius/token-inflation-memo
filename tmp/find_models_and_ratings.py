import re
import json

def extract_and_dump_models(filename, prefix):
    print(f"Parsing {filename}...")
    with open(filename, 'r', encoding='utf-8') as f:
        text = f.read()
        
    # Let's search for "initialModels"
    idx = text.find('"initialModels":')
    if idx == -1:
        print("Could not find 'initialModels'")
        return
        
    print(f"Found 'initialModels' at character {idx}")
    
    # Let's extract the list starting at '['
    start_list = text.find('[', idx)
    if start_list == -1:
        print("Could not find '[' after 'initialModels'")
        return
        
    # Parenthesis balancing for [ ]
    bracket_count = 0
    end_list = -1
    for i in range(start_list, len(text)):
        if text[i] == '[':
            bracket_count += 1
        elif text[i] == ']':
            bracket_count -= 1
            if bracket_count == 0:
                end_list = i + 1
                break
                
    if end_list == -1:
        print("Could not balance brackets for initialModels")
        return
        
    raw_list_str = text[start_list:end_list]
    print(f"Extracted initialModels list string length: {len(raw_list_str)}")
    
    # We can clean up reference tokens to make it valid JSON
    # Common reference tokens are like $undefined, $18, $L18, etc.
    # Let's see what reference tokens are in here
    tokens = re.findall(r'"\$[^"]+"', raw_list_str)
    print(f"Unique reference tokens: {set(tokens[:20])}")
    
    # Let's write the raw initialModels list to a file for analysis
    with open(f"tmp/{prefix}_initialModels_raw.txt", "w", encoding="utf-8") as out:
        out.write(raw_list_str)
        
    # Let's also do a simple regex search to see if we can find model display names, rating, and organization
    # Let's see if we can search for the "ratingTable" or rankings list in the text.
    # Ratings are usually in a separate part of the Next.js state.
    # Let's find `"ratingTable":` or `"rating":` or `"ratingUpper":`
    rating_idx = text.find('"ratingTable":')
    if rating_idx == -1:
        # Let's try searching for '"rating":'
        rating_idx = text.find('"rating":')
        
    if rating_idx != -1:
        print(f"Found ratings indicator at {rating_idx}")
        # Let's extract the containing structure
        # Let's search for the bracket or brace that starts the array/object
        # Let's find '[' or '{' after the key
        start_char = text.find('[', rating_idx)
        if start_char == -1 or start_char > rating_idx + 50:
            start_char = text.find('{', rating_idx)
            
        if start_char != -1:
            # Let's extract the list or dict
            opener = text[start_char]
            closer = ']' if opener == '[' else '}'
            count = 0
            end_char = -1
            for i in range(start_char, len(text)):
                if text[i] == opener:
                    count += 1
                elif text[i] == closer:
                    count -= 1
                    if count == 0:
                        end_char = i + 1
                        break
            if end_char != -1:
                rating_str = text[start_char:end_char]
                print(f"Extracted ratings structure of length {len(rating_str)}")
                with open(f"tmp/{prefix}_ratings_raw.txt", "w", encoding="utf-8") as out:
                    out.write(rating_str)
            else:
                print("Could not balance ratings structure")
        else:
            print("Could not find start of ratings structure")
    else:
        print("Could not find ratings key")

if __name__ == "__main__":
    extract_and_dump_models("tmp/text_concatenated.txt", "text")
    extract_and_dump_models("tmp/coding_concatenated.txt", "coding")
