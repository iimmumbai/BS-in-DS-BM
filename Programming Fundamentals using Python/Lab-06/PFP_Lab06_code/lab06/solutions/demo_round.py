# A scripted game of Hangman: the same guesses every time, shown as if typed
import builtins
from hangman import hangman

typed = iter(["e", "z", "ee", "e", "i", "p", "a", "l"])


def fake_input(prompt):
    answer = next(typed)
    print(prompt + answer)
    return answer


builtins.input = fake_input
hangman("apple")
