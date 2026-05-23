import os

def print_ratings_raw(filepath):
    print(f"Content of {filepath}:")
    if os.path.exists(filepath):
        with open(filepath, 'r', encoding='utf-8') as f:
            print(f.read())
    else:
        print("File does not exist")

if __name__ == "__main__":
    print_ratings_raw("tmp/text_ratings_raw.txt")
