"""A tiny collection of string helper functions."""


def reverse_text(text):
    """Return the given text reversed."""
    return text[::-1]


def count_vowels(text):
    """Return the number of vowels (a, e, i, o, u) in the text."""
    vowels = "aeiou"
    return sum(1 for char in text.lower() if char in vowels)
