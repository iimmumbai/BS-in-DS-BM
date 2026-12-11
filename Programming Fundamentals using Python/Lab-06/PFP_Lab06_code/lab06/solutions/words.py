# A small word list for Hangman, and a function that picks one
import random

WORDS = [
    "python", "mumbai", "monsoon", "ledger", "invoice", "market",
    "dabbawala", "cricket", "rupee", "startup", "budget", "chai",
    "variable", "function", "loop", "string", "doctest", "helper",
    "algorithm", "dictionary", "keyboard", "pipeline", "analyst",
]


def choose_word():
    """Return a random word from WORDS."""
    return random.choice(WORDS)
