import sys

if len(sys.argv) != 2:
	print("Usage: python3 main.py <path_to_book>")
	sys.exit(1)
else:
	book_path = sys.argv[1]
from stats import get_word_count
from stats import get_letter_count
from stats import make_sorted_list

def get_book_text(book_filepath):
	with open(book_filepath) as f:
		file_contents = f.read()
		return file_contents



def main():
	book_path = sys.argv[1]
	data = get_book_text(sys.argv[1])
	total = get_word_count(data)
	

	total_letter = get_letter_count(data)
	

	letter_report = make_sorted_list(total_letter)
	
	print("============ BOOKBOT ============")
	print(f"Analyzing book found at {book_path}")
	print("----------- Word Count ----------")
	print(f"Found {total} total words")
	print("--------- Character Count -------")

	for item in letter_report:
		if item["char"].isalpha():
			print(f"{item['char']}: {item['num']}")

	print("============= END ===============")
main()

