from typing import TypedDict

def get_num_words(text:str) -> int:
    num_words:int = 0
    splitted_text = text.split()
    for word in splitted_text:
        num_words += 1
    print(f"Found {num_words} total words")
    pass


def get_chars(text: str) -> dict[str,int]:
    counts:dict[str,int] = {}
    lowercase_text: str = text.lower()
    for char in lowercase_text:
        if char not in counts:
            counts[char] = 0
        counts[char] += 1
    # print(counts)
    return counts

class CharacterCount(TypedDict):
    char: str
    num: int

def sort_dict(dictionary:dict[str,int]) -> list[CharacterCount]:
    sorted_list:list[CharacterCount] = []

    for key,value in dictionary.items():
        if key.isalpha():
            sorted_list.append({
                "char": key,
                "num": value
            })

    sorted_list.sort(key=lambda item: item["num"], reverse=True)
    for item in sorted_list:
        print(f"{item['char']}: {item['num']}")
    return sorted_list


# Import and call the function in main.py, and capture the result.
# Print the report to the console as shown above. If the character is not an alphabetical character (using the .isalpha() method), just skip it. (Be sure to match the expected output in the CLI tests!)
