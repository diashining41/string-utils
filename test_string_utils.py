from string_utils import reverse_text, count_vowels


def test_reverse_text():
    assert reverse_text("hello") == "olleh"
    assert reverse_text("") == ""


def test_count_vowels():
    assert count_vowels("hello") == 2
    assert count_vowels("HELLO") == 2  # case-insensitive
    assert count_vowels("xyz") == 0
    assert count_vowels("") == 0
