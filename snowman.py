import random
from wonderwords import RandomWord
SNOWMAN_MAX_WORD_LENGTH = 8
SNOWMAN_MIN_WORD_LENGTH = 5

MAX_W_GUESSES = 7

SNOWMAN_GRAPHIC = [
    '*   *   *  ',
    '*    _  *  ',
    '   _[_]_ * ',
    '  * (")    ',
    '  \\( : )/ *',
    '* (_ : _)  ',
    '-----------'
]

def get_letter_from_user (wrong_guesses_list, correct_guesses_list):
    valid_input = False
    user_input_string = None

    while not valid_input:
        user_input_string = input("Guess a letter: ")
        
        if len(user_input_string) == 1 and user_input_string.isalpha():
            valid_input = True
        elif user_input_string in wrong_guesses_list or user_input_string in correct_guesses_list:
            print("You have already guessed that letter")
        else:            
            print("Invalid letter please enter a single character")  
    return user_input_string

def print_snowman(wrong_guess_c):
    for i in range(MAX_W_GUESSES - wrong_guess_c, MAX_W_GUESSES):
        print(SNOWMAN_GRAPHIC[i])

def snowman():
    random_word_generator = RandomWord()
    snowman_word = random_word_generator.word(
        word_min_length=SNOWMAN_MIN_WORD_LENGTH,
        word_max_length=SNOWMAN_MAX_WORD_LENGTH
    )

    correct_guesses_list = []
    wrong_guesses_list = []

    while len(wrong_guesses_list) < MAX_W_GUESSES and len(correct_guesses_list) < len(snowman_word):
        user_input = get_letter_from_user(wrong_guesses_list, correct_guesses_list)
        
        if user_input in snowman_word:
            print("You guessed a letter that's in the word!")
            correct_guesses_list.append(user_input)
        else:
            print(f"The letter {user_input} is not in the word")
            wrong_guesses_list.append(user_input)

        print_snowman(len(wrong_guesses_list))
    print(f"Wrong guesses: {wrong_guesses_list}")


snowman()