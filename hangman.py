import random

def load_words(filename="words.txt"):
    try:
        with open(filename) as f:
            words = [w.strip().lower() for w in f
                     if w.strip().isalpha() and len(w.strip()) >= 4]
        if words:
            return words
    except FileNotFoundError:
        pass
    return ["python", "hangman", "program", "keyboard", "internship", "developer"]

def choose_word(words):
    return random.choice(words)
def display_word(word, guessed):
    return " ".join(letter if letter in guessed else "_" for letter in word)
HANGMAN_STAGES = [
r"""
  +---+
  |   |
      |
      |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
      |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
  |   |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========""",
r"""
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========""",
]
def get_guess(guessed):
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single letter.")
        elif guess in guessed:
            print("You already guessed that. No penalty, try another!")
        else:
            return guess
def play_game():
    word = choose_word(load_words())
    guessed = set()
    wrong = 0
    max_wrong = 6

    while wrong < max_wrong:
        print(HANGMAN_STAGES[wrong])
        print("\nWord:", display_word(word, guessed))
        print("Guessed:", " ".join(sorted(guessed)) or "none")
        print(f"Attempts left: {max_wrong - wrong}")

        guess = get_guess(guessed)
        guessed.add(guess)

        if guess in word:
            print("Good guess!")
            if all(letter in guessed for letter in word):
                print(f"\n🎉 YOU WIN! The word was '{word}'.")
                return
        else:
            wrong += 1
            print("Wrong guess!")

    print(HANGMAN_STAGES[max_wrong])
    print(f"\n💀 GAME OVER! The word was '{word}'.")
def main():
    print("=== HANGMAN ===")
    while True:
        play_game()
        if input("\nPlay again? (y/n): ").strip().lower() != "y":
            print("Thanks for playing!")
            break
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame ended. Thanks for playing!")