def reverse_string(s):
    return s[::-1]

def count_vowels(s):
    vowels = "aeiouAEIOUаеёиоуыэюяАЕЁИОУЫЭЮЯ"
    return sum(1 for char in s if char in vowels)

def capitalize_words(s):
    return " ".join(word.capitalize() for word in s.split())
