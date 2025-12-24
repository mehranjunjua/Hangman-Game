import random

def hangman():
    
    words = ["apple", "banana", "cherry", "grape", "orange"]
    
    
    word_to_guess = random.choice(words)
    word_length = len(word_to_guess)
    
    guessed_word = ["_"] * word_length
    
    incorrect_guesses = 0
    max_incorrect_guesses = 6
    
    guessed_letters = set()

    print("Welcome to Hangman!")
    print("You have", max_incorrect_guesses, "incorrect guesses allowed.")
    print("Try to guess the word!")

    while incorrect_guesses < max_incorrect_guesses:
        print("\nCurrent word:", " ".join(guessed_word))
        print(f"Guessed letters: {', '.join(sorted(guessed_letters))}")
        print(f"You have {max_incorrect_guesses - incorrect_guesses} incorrect guesses left.")
        
        guess = input("Guess a letter: ").lower()
        
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a valid letter.")
            continue
        
        if guess in guessed_letters:
            print("You've already guessed that letter. Try a different one.")
            continue
        
        guessed_letters.add(guess)
        
        if guess in word_to_guess:
            print(f"Good guess! {guess} is in the word.")
            for i in range(word_length):
                if word_to_guess[i] == guess:
                    guessed_word[i] = guess
        else:
            print(f"Oops! {guess} is not in the word.")
            incorrect_guesses += 1
        
        if "_" not in guessed_word:
            print(f"Congratulations! You've guessed the word: {''.join(guessed_word)}")
            break
    else:
        print(f"Game Over! The word was: {word_to_guess}")

if __name__ == "__main__":
    hangman()
