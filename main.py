import sys
from stats import get_num_words, get_character_count, sorted_dicts

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

book = sys.argv[1]

def get_book_text(book):
    file_contents = ""
    with open(book) as f:
        file_contents = f.read()
    return file_contents

def main(book):
    book_path = book
    text = get_book_text(book_path)
    num_words = get_num_words(text)
    character_count = get_character_count(text)
    dictionary = sorted_dicts(text)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for letter in dictionary:
        print(f"{letter["char"]}: {letter["num"]}")

main(book)