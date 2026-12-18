"""CodeAlpha Task 1: Text-based Hangman Game."""
import random

WORDS = ["python", "internship", "variable", "function", "keyboard"]
MAX_WRONG = 6

STAGES = [
    "\n  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "\n  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def display_word(word, guessed):
    return " ".join(ch if ch in guessed else "_" for ch in word)


def play():
    word = random.choice(WORDS)
    guessed, wrong = set(), set()

    print("=== HANGMAN ===")
    print(f"Guess the word. You can make {MAX_WRONG} wrong guesses.")

    while len(wrong) < MAX_WRONG:
        print(STAGES[len(wrong)])
        print("\nWord:", display_word(word, guessed))
        print("Wrong guesses:", " ".join(sorted(wrong)) or "-")
        print(f"Lives left: {MAX_WRONG - len(wrong)}")

        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed or guess in wrong:
            print("You already guessed that letter.")
        elif guess in word:
            guessed.add(guess)
            print("Good guess!")
            if all(ch in guessed for ch in word):
                print("\nWord:", display_word(word, guessed))
                print(f"You won! The word was '{word}'.")
                return
        else:
            wrong.add(guess)
            print("Wrong guess!")

    print(STAGES[MAX_WRONG])
    print(f"\nGame over! The word was '{word}'.")


def main():
    while True:
        play()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
