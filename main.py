from stats import get_word_count, character_count, sort_dictionaries
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1]
    word_count = get_word_count(get_book_text(file_path))
    character_map = character_count(get_book_text(file_path))
    sorted_list = sort_dictionaries(character_map)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for dic in sorted_list:
        if dic["char"].isalpha():
            print(f'{dic["char"]}: {dic["num"]}')
    print("============= END ===============")
    
main()
    