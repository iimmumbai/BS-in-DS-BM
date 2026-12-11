# Hangman, built from small helper functions
# Test the helpers with: python -m doctest -v hangman.py
import string

VOWELS = "aeiou"


def is_word_guessed(secret_word, letters_guessed):
    """Return True if every letter of secret_word has been guessed.

    >>> is_word_guessed("apple", ["e", "i", "k", "p", "r", "s"])
    False
    >>> is_word_guessed("apple", ["a", "e", "l", "p"])
    True
    >>> is_word_guessed("apple", [])
    False
    """
    for letter in secret_word:
        if letter not in letters_guessed:
            return False
    return True


def get_guessed_word(secret_word, letters_guessed):
    """Return secret_word with each unguessed letter shown as _.

    >>> get_guessed_word("apple", ["e", "i", "k", "p", "r", "s"])
    '_ p p _ e'
    >>> get_guessed_word("apple", [])
    '_ _ _ _ _'
    """
    shown = []
    for letter in secret_word:
        if letter in letters_guessed:
            shown.append(letter)
        else:
            shown.append("_")
    return " ".join(shown)


def get_available_letters(letters_guessed):
    """Return the letters not yet guessed, in alphabetical order.

    >>> get_available_letters(["e", "i", "k", "p", "r", "s"])
    'abcdfghjlmnoqtuvwxyz'
    >>> len(get_available_letters([]))
    26
    """
    available = ""
    for letter in string.ascii_lowercase:
        if letter not in letters_guessed:
            available += letter
    return available


def penalty(letter):
    """Cost of a miss: 2 guesses for a vowel, else 1.

    >>> penalty("e")
    2
    >>> penalty("k")
    1
    """
    if letter in VOWELS:
        return 2
    return 1


def score(secret_word, guesses_left):
    """Score: guesses left × different letters.

    >>> score("apple", 3)
    12
    >>> score("tact", 1)
    3
    """
    return guesses_left * len(set(secret_word))


def ask_letter(letters_guessed):
    """Ask until the player types a new letter; return it."""
    while True:
        guess = input("Guess a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Please type a single letter.")
        elif guess in letters_guessed:
            print(f"You already guessed {guess}.")
        else:
            return guess


def hangman(secret_word, guesses_left=6):
    """Play one game of Hangman in the terminal."""
    letters_guessed = []
    print(f"I'm thinking of a word with {len(secret_word)} letters.")
    while guesses_left > 0:
        print("-" * 32)
        print(f"Guesses left: {guesses_left}")
        print("Available:", get_available_letters(letters_guessed))
        letter = ask_letter(letters_guessed)
        letters_guessed.append(letter)
        board = get_guessed_word(secret_word, letters_guessed)
        if letter in secret_word:
            print("Good guess:", board)
        else:
            guesses_left -= penalty(letter)
            print("Not in my word:", board)
        if is_word_guessed(secret_word, letters_guessed):
            print("You won! Your score:", score(secret_word, guesses_left))
            return
    print(f"Out of guesses. The word was {secret_word}.")
