from string_utils import reverse_text, count_vowels


def test_reverse_text():
    assert reverse_text("hello") == "olleh"
    assert reverse_text("") == ""


# NOTE: count_vowels has no test yet — added in the first PR.
