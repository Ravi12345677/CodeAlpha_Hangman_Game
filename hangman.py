import random
import sys

WORDS = [
    "python", "hangman", "developer", "computer", "programming",
    "algorithm", "keyboard", "internet", "variable", "function"
]

def choose_word():
    return random.choice(WORDS).lower()

def display_state(secret, guessed):
    shown = " ".join(c if c in guessed else "_" for c in secret)
    return shown

def play():
    secret = choose_word()
    guessed = set()
    wrong_guesses = set()
    max_wrong = 6

    print("Welcome to Hangman! Guess letters to find the secret word.")
    while True:
        print("\nWord: ", display_state(secret, guessed))
        print("Wrong guesses ({}/{}): {}".format(len(wrong_guesses), max_wrong, " ".join(sorted(wrong_guesses))))
        guess = input("Enter a letter (or full word), or type 'quit': ").strip().lower()
        if not guess:
            continue
        if guess == "quit":
            print("Bye!")
            return
        if len(guess) == 1:
            if not guess.isalpha():
                print("Please enter a letter (a-z).")
                continue
            if guess in guessed or guess in wrong_guesses:
                print("You already tried", guess)
                continue
            if guess in secret:
                guessed.add(guess)
                print("Good guess!")
            else:
                wrong_guesses.add(guess)
                print("Wrong!")
        else:
            # user guessed full word
            if guess == secret:
                print("\nYou guessed the word! The word was:", secret)
                break
            else:
                print("Incorrect word guess.")
                wrong_guesses.add(guess)
        # win check
        if all(c in guessed for c in secret):
            print("\nCongratulations — you found the word:", secret)
            break
        if len(wrong_guesses) >= max_wrong:
            print("\nGame over. The word was:", secret)
            break

if __name__ == "__main__":
    while True:
        play()
        again = input("\nPlay again? (y/n): ").strip().lower()
        if again != "y":
            print("Thanks for playing!")
            sys.exit(0)
