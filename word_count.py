import string
from collections import defaultdict

def count_words():
    text = input("Type a sentence: ")
    clean_text = text.translate(str.maketrans('','',string.punctuation))
    words = clean_text.lower().split()
    count_dict = defaultdict(int)

    for word in words:
        count_dict[word] += 1
    print(count_dict)
    return count_dict

count_words()