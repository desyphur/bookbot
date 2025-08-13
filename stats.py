def get_num_words(text):
    words = text.split()
    return len(words)

def get_character_count(text):
    letter_count = {}
    text = text.lower()
    for i in text:
        if i in letter_count:
            letter_count[i] += 1
        else:
            letter_count[i] = 1
    return letter_count

def sort_on(text):
    return text["num"]

def sorted_dicts(text):
    dicts = get_character_count(text)
    sorted = []
    for letter in dicts:
        if letter.isalpha():
            sorted.append({"char": letter, "num": dicts[letter]})
    sorted.sort(reverse=True, key=sort_on)
    return sorted