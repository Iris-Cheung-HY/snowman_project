SNOWMAN_WORD = "broccoli"
MAX_W_GUESSES = 7


def get_letter_from_user ():
    valid_input = False
    user_input_string = None

    while not valid_input:
        user_input_string = input("Gueess a letter: ")
        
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
    correct_guesses = 0
    wrong_guesses = 0

    while wrong_guesses < MAX_W_GUESSES and correct_guesses < len(SNOWMAN_WORD):
        user_input = get_letter_from_user()
        
        if user_input in SNOWMAN_WORD:
            print("You guessed a letter that's in the word!")
            correct_guesses += 1
        else:
            print(f"The letter {user_input} is not in the word")
            wrong_guesses += 1

    print_snowman(wrong_guess_c)
    print(f"You made {correct_guesses} correct and {wrong_guesses} incorrect gusses")




snowman()