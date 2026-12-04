def get_word_input():
    print("Please enter a 5-letter word (with spaces):")
    return list(input().strip().lower().split())

def get_characters_in_word():
    print("Please enter the characters in the word (with spaces):")
    return list(input().strip().lower().split())

def get_characters_in_correct_position():
    correct_characters = []
    for i in range(5):
        print(f"Is the character in position {i + 1} correct? (y/n):")
        response = input().strip().lower()
        if response == 'y':
            correct_characters.append(True)
        else:
            correct_characters.append(False)
    return correct_characters