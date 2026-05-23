import re
import os
import json
import ast

def extract_next_f_push_robust(filepath, prefix):
    print(f"Processing {filepath}...")
    if not os.path.exists(filepath):
        print(f"File not found: {filepath}")
        return
        
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # We want to find all occurrences of self.__next_f.push(
    # and balance parentheses
    start_pattern = "self.__next_f.push("
    idx = 0
    chunks = []
    
    while True:
        idx = html.find(start_pattern, idx)
        if idx == -1:
            break
            
        # Parenthesis balancing
        p_start = idx + len(start_pattern)
        bracket_count = 1
        p_end = -1
        for i in range(p_start, len(html)):
            if html[i] == '(':
                bracket_count += 1
            elif html[i] == ')':
                bracket_count -= 1
                if bracket_count == 0:
                    p_end = i
                    break
        if p_end == -1:
            print(f"Unmatched parenthesis starting at {idx}")
            idx += 1
            continue
            
        arg_str = html[p_start:p_end].strip()
        # The argument should be a JS array, let's parse it
        # E.g., [1, "string"]
        # Since it is a string representation of a JS array, let's try to extract the string inside it.
        # It usually starts with [num, " and ends with "] or similar.
        # Let's search for the first double quote and the last double quote.
        first_quote = arg_str.find('"')
        last_quote = arg_str.rfind('"')
        if first_quote != -1 and last_quote != -1 and last_quote > first_quote:
            s_content = arg_str[first_quote+1:last_quote]
            # s_content is a JS string literal, which may contain escaped characters.
            # We can unescape it in Python.
            # To do that, we can wrap it in double quotes and use json.loads or unicode_escape.
            # Let's try decoding unicode escapes and other common escapes.
            try:
                # We can construct a valid JSON string by replacing raw newlines with \n and escaping quotes
                # But since it's already an escaped JS string, let's see if we can decode it with 'unicode_escape'
                # after encoding to bytes.
                # First let's clean up JS-specific escapes if needed, but 'unicode_escape' usually works well.
                # Standard way to decode JS string in Python:
                decoded = s_content.encode('utf-8').decode('unicode-escape')
                chunks.append(decoded)
            except Exception as e:
                # Fallback: just append the raw string or try json.loads on a cleaned version
                # Let's try replacing \\ and \" manually
                try:
                    # Let's do raw replacement of common escapes
                    cleaned = s_content.replace('\\"', '"').replace('\\\\', '\\').replace('\\n', '\n').replace('\\t', '\t')
                    chunks.append(cleaned)
                except Exception as ex:
                    chunks.append(s_content)
        else:
            # Maybe it's a number or simple array
            pass
            
        idx = p_end + 1
        
    full_str = "".join(chunks)
    print(f"Extracted concatenated string size: {len(full_str)} characters.")
    
    with open(f"tmp/{prefix}_concatenated.txt", "w", encoding="utf-8") as out:
        out.write(full_str)
        
    return full_str

if __name__ == "__main__":
    os.makedirs("tmp", exist_ok=True)
    extract_next_f_push_robust(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\22\content.md", "text")
    extract_next_f_push_robust(r"C:\Users\tiger\.gemini\antigravity\brain\fd085c51-21ba-49e7-aca2-4cfe0725ee73\.system_generated\steps\26\content.md", "coding")
