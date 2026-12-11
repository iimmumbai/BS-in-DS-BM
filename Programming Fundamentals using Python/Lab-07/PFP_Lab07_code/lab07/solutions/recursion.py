# Three small recursive functions. Test with: python -m doctest -v recursion.py


def factorial(n):
    """Return n! for a whole number n >= 0.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    if n == 0:
        return 1
    return n * factorial(n - 1)


def digit_sum(n):
    """Return the sum of the digits of n >= 0.

    >>> digit_sum(2026)
    10
    >>> digit_sum(7)
    7
    """
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)


def is_palindrome(text):
    """Is text a palindrome? Case is ignored.

    >>> is_palindrome("Malayalam")
    True
    >>> is_palindrome("Mumbai")
    False
    """
    text = text.lower()
    if len(text) <= 1:
        return True
    if text[0] != text[-1]:
        return False
    return is_palindrome(text[1:-1])
