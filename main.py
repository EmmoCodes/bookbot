def main(filepath):
    text = get_book_text(filepath)
    get_words(text)


def get_book_text(filepath) -> str:
    with open(filepath, "r") as file:
        book:str = file.read()
        return book
    

# Assignment

#     Write a new function that accepts the text from the book as a string, and returns the number of words in the string. The .split() method will be helpful here.
#     Instead of printing the books contents, print this message to the console:

# Found {num_words} total words

# Replace {num_words} with the actual number of words in the book.

def get_words(text:str) -> int:
    num_words:int = 0
    # print(text)
    for words in text:
        num_words += 1
    print(num_words)
    pass


get_words("/Users/marco/workspace/bootdev/bookbot/books/frankenstein.txt")
main("/Users/marco/workspace/bootdev/bookbot/books/frankenstein.txt")