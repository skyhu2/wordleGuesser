import json

def get_words():
    with open('.\data\words_dictionary.json', encoding="utf-8") as file:
        data = json.load(file)
    return list(data.keys())

def filter_words(data):
    actualData = []
    for word in data:
        if len(word) == 5:
            actualData.append(word)
    return actualData

def write_to_file(data):
    with open('.\data\wordle_words.json', encoding='utf-8', mode='w') as file:
        json.dump(data, file)

def sort_words_into_alphabet_dict(data):
    alphabet_dict = {}
    for letter in 'abcdefghijklmnopqrstuvwxyz':
        alphabet_dict[letter] = [word for word in data if letter in word]
    return alphabet_dict

if __name__ == '__main__':
    data = get_words()
    actualData = filter_words(data)
    alphabet_dict = sort_words_into_alphabet_dict(actualData)
    write_to_file(alphabet_dict)