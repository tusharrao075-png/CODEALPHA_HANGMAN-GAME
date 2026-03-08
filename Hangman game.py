import random

# 1. Define a small list of 5 predefined words
word_list = ["python", "java", "ruby", "code", "game"]

# 2. Select a random word from the list
secret_word = random.choice(word_list)

# 3. Initialize game variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

print("Welcome to Hangman!")
print("You have 6 incorrect guesses to find the word.")

# 4. Main Game Loop (while loop)
while wrong_guesses < max_wrong_guesses:
    
    # Display the current state of the word (underscores for hidden letters)
    display_word = ""
    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "
    
    print(f"\nWord: {display_word}")
    print(f"Wrong Guesses: {wrong_guesses} / {max_wrong_guesses}")
    print(f"Guessed Letters: {', '.join(guessed_letters)}")

    # Check if the player has won (no underscores left)
    if "_" not in display_word:
        print("\n Congratulations! You guessed the word correctly!")
        break

    # 5. Get User Input
    guess = input("Guess a letter: ").lower()

    # Input Validation (if-else)
    if len(guess) != 1 or not guess.isalpha():
        print(" Invalid input. Please enter a single letter.")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.")
        continue

    # 6. Check if the guess is correct
    guessed_letters.append(guess)
    
    if guess in secret_word:
        print("Correct guess!")
    else:
        print("Wrong guess!")
        wrong_guesses += 1

# 7. Game Over Condition
if wrong_guesses == max_wrong_guesses:
    print("\n Game Over!")
    print(f"The word was: {secret_word}")
