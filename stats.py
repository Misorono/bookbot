def get_word_count(path):

	each_word = path.split()
	total_words = len(each_word)
	return total_words

def get_letter_count(path):
	letter_dict = {}
	lower_case = path.lower()
	for i in lower_case:
        	if i not in letter_dict:
                	letter_dict[i] = 1
        	else:
                	letter_dict[i] += 1
	return letter_dict


def sort_on(item):
        return item["num"]

def make_sorted_list(letter_dict):
	new_list = []
	for k, v in letter_dict.items():
		new_list.append({"char": k, "num": v})

		new_list.sort(key=sort_on, reverse=True)
	return new_list
