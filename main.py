from stats import get_num_words, get_chars, sort_dict
import sys

def main(filepath):
    


    text = get_book_text(filepath)
    get_num_words(text)
    dictionary = get_chars(text)
    sort_dict(dictionary)


def get_book_text(filepath) -> str:
    with open(filepath, "r") as file:
        book:str = file.read()
        return book
    
    get_words(book)

if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
        
main(sys.argv[1])