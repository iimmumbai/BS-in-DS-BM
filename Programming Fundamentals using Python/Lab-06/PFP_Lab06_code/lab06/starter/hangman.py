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
    # TODO A: loop over secret_word; return False as soon as a letter
    #         is missing from letters_guessed. If none is missing, return True.


def get_guessed_word(secret_word, letters_guessed):
    """Return secret_word with each unguessed letter shown as _.

    >>> get_guessed_word("apple", ["e", "i", "k", "p", "r", "s"])
    '_ p p _ e'
    >>> get_guessed_word("apple", [])
    '_ _ _ _ _'
    """
    # TODO B: build a list with the letter if guessed, else "_",
    #         then join it with spaces: " ".join(shown)


def get_available_letters(letters_guessed):
    """Return the letters not yet guessed, in alphabetical order.

    >>> get_available_letters(["e", "i", "k", "p", "r", "s"])
    'abcdfghjlmnoqtuvwxyz'
    >>> len(get_available_letters([]))
    26
    """
    # TODO C: start from "" and add each letter of string.ascii_lowercase
    #         that is not in letters_guessed


def penalty(letter):
    """Cost of a miss: 2 guesses for a vowel, else 1.

    TODO D: write two doctests first, run them, then the body.
    """


def score(secret_word, guesses_left):
    """Score: guesses left × different letters.

    TODO D: write two doctests first, run them, then the body.
    """


def ask_letter(letters_guessed):
    """Ask until the player types a new letter; return it."""
    # TODO E: while True: read a guess with input(), .strip().lower() it.
    #         Not one letter (len, .isalpha())? Print a message.
    #         Already guessed? Print a message. Otherwise return it.


def hangman(secret_word, guesses_left=6):
    """Play one game of Hangman in the terminal."""
    letters_guessed = []
    print(f"I'm thinking of a word with {len(secret_word)} letters.")
    while guesses_left > 0:
        print("-" * 32)
        print(f"Guesses left: {guesses_left}")
        # TODO F1: show the available letters (get_available_letters)
        # TODO F2: ask for a letter (ask_letter) and append it to letters_guessed
        # TODO F3: board = get_guessed_word(...); in the word? print "Good guess:"
        #          and the board. Not in it? subtract penalty(letter), print "Not in my word:"
        # TODO F4: word guessed? print the win message with score(...), then return
        break   # placeholder: delete this line
    print(f"Out of guesses. The word was {secret_word}.")
