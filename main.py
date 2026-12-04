from Backend.processData import filter_words_first_round, filter_words

if __name__ == '__main__':
    for i in range(1, 6):
        if i == 1:
            filtered_words = filter_words_first_round()
        else:
            filtered_words = filter_words()
        print(f"Possible words: {filtered_words}")