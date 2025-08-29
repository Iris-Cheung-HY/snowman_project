import random
from wonderwords import RandomWord
SNOWMAN_MAX_WORD_LENGTH = 8
SNOWMAN_MIN_WORD_LENGTH = 5

MAX_W_GUESSES = 7


def get_letter_from_user ():
    valid_input = False
    user_input_string = None

    while not valid_input:
        user_input_string = input("Guess a letter: ")
        
        if len(user_input_string) == 1 and user_input_string.isalpha():
            valid_input = True
        else:            
            print("Invalid letter please enter a single character")  
    return user_input_string

def print_snowman(wrong_guess_c):
    for i in range(MAX_W_GUESSES - wrong_guess_c, MAX_W_GUESSES):
        if i == 0:
            print(SNOWMAN_0)
        elif i == 1:
            print(SNOWMAN_1)
        elif i == 2:
            print(SNOWMAN_2)
        elif i == 3:
            print(SNOWMAN_3)
        elif i == 4:
            print(SNOWMAN_4)
        elif i == 5:
            print(SNOWMAN_5)
        elif i == 6:
            print(SNOWMAN_6)

def snowman():
    random_word_generator = RandomWord()
    snowman_word = random_word_generator.word(
        word_min_length=SNOWMAN_MIN_WORD_LENGTH,
        word_max_length=SNOWMAN_MAX_WORD_LENGTH
    )

    correct_guesses = 0
    wrong_guesses_list = []

    while wrong_guesses < MAX_W_GUESSES and correct_guesses < len(snowman_word):
        user_input = get_letter_from_user()
        
        if user_input in snowman_word:
            print("You guessed a letter that's in the word!")
            correct_guesses += 1
        else:
            print(f"The letter {user_input} is not in the word")
            wrong_guesses_list.append(user_input)

        print_snowman(len(wrong_guesses_list))
    print(f"Wrong guesses: {wrong_guesses_list}")




snowman()