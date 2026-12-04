from UI.wordInput import *
import json

narrowed_down_words = []

def grab_word_data():
    word = get_word_input()
    characters_in_word = get_characters_in_word()
    characters_in_correct_position = get_characters_in_correct_position()
    characters_not_in_word = get_characters_not_in_word(word, characters_in_word)
    return word, characters_in_word, characters_in_correct_position, characters_not_in_word

def get_characters_not_in_word(word, characters_in_word):
    return [char for char in word if char not in characters_in_word]

def get_all_words():
    with open('.\data\wordle_words.json', encoding="utf-8") as file:
        data = json.load(file)
    return data

def filter_words_by_letter_containment(filtered_words, characters_in_word, characters_not_in_word):
    all_words = get_all_words()
    for alphabet_letter in all_words:
        if alphabet_letter in characters_in_word:
            filtered_words = list(set(filtered_words + all_words[alphabet_letter]))
    for word in filtered_words:
        if any(char in word for char in characters_not_in_word):
            filtered_words.remove(word)
    return filtered_words

def filter_words_by_correct_position(filtered_words, word, characters_in_correct_position):
    for i in range(len(word)):
        if characters_in_correct_position[i]:
            filtered_words = [w for w in filtered_words if w[i] == word[i]]
    return filtered_words

def filter_words_first_round():
    word, characters_in_word, characters_in_correct_position, characters_not_in_word = grab_word_data()

    filtered_words = filter_words_by_letter_containment([], characters_in_word, characters_not_in_word)
    filtered_words = filter_words_by_correct_position(filtered_words, word, characters_in_correct_position)
    global narrowed_down_words
    narrowed_down_words = filtered_words
    return filtered_words

def filter_words():
    global narrowed_down_words
    word, characters_in_word, characters_in_correct_position, characters_not_in_word = grab_word_data()

    filtered_words = filter_words_by_letter_containment(narrowed_down_words, characters_in_word, characters_not_in_word)
    filtered_words = filter_words_by_correct_position(filtered_words, word, characters_in_correct_position)
    narrowed_down_words = filtered_words
    return filtered_words