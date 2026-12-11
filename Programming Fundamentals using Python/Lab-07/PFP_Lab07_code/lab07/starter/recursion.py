# Three small recursive functions. Test with: python -m doctest -v recursion.py


def factorial(n):
    """Return n! for a whole number n >= 0.

    >>> factorial(5)
    120
    >>> factorial(0)
    1
    """
    # TODO 1: base case n == 0, then n times the factorial of n - 1


def digit_sum(n):
    """Return the sum of the digits of n >= 0.

    >>> digit_sum(2026)
    10
    >>> digit_sum(7)
    7
    """
    # TODO 2: base case: one digit. Otherwise last digit (n % 10)
    #         plus the digit sum of the rest (n // 10)


def is_palindrome(text):
    """Is text a palindrome? Case is ignored.

    >>> is_palindrome("Malayalam")
    True
    >>> is_palindrome("Mumbai")
    False
    """
    # TODO 3: lowercase it; 0 or 1 characters is a palindrome;
    #         different ends is not; otherwise check text[1:-1]
