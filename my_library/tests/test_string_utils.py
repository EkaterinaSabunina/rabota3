from my_library.string_utils import reverse_string, count_vowels, capitalize_words

def test_reverse_string():
    assert reverse_string("hello") == "olleh"
    assert reverse_string("Python") == "nohtyP"
    assert reverse_string("") == ""

def test_count_vowels():
    assert count_vowels("Hello World") == 3
    assert count_vowels("Python") == 1
    assert count_vowels("aeiou") == 5
    assert count_vowels("Привет") == 2

def test_capitalize_words():
    assert capitalize_words("hello world") == "Hello World"
    assert capitalize_words("python programming") == "Python Programming"
    assert capitalize_words("") == ""
