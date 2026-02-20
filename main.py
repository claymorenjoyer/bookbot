import sys
from stats import count_words, count_chars,sort_char_counts

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

def main():

    try:
        file_content = get_book_text(sys.argv[1])
    except:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {sys.argv[1]}")
    print("----------- Word Count ----------")
    count_words(file_content)
    print("--------- Character Count -------")
    char_dict = count_chars(file_content)
    sort_char_counts(char_dict)
    print("============= END ===============")

main()



