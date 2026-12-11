# Take-home: hints for Hangman (MIT 6.0001 Problem Set 2, part 3)


def match_with_gaps(my_word, other_word):
    """Return True if other_word fits the pattern my_word, like '_ p p _ e'.

    A letter already shown cannot also hide in a gap.

    >>> match_with_gaps("_ p p _ e", "apple")
    True
    >>> match_with_gaps("_ p p _ e", "apply")
    False
    >>> match_with_gaps("a p _ l e", "apple")
    False
    >>> match_with_gaps("_ _ _", "apple")
    False
    """
    shown = my_word.split()
    if len(shown) != len(other_word):
        return False
    for i in range(len(shown)):
        if shown[i] == "_":
            if other_word[i] in shown:
                return False
        elif shown[i] != other_word[i]:
            return False
    return True


def show_possible_matches(my_word, words):
    """Return the words from words that fit my_word.

    >>> show_possible_matches("_ p p _ e", ["apple", "ample", "apply", "upped"])
    ['apple']
    >>> show_possible_matches("t _ _ t", ["tact", "test", "tilt", "toad"])
    ['tact', 'test', 'tilt']
    """
    matches = []
    for word in words:
        if match_with_gaps(my_word, word):
            matches.append(word)
    return matches
