from my_library.math_utils import calculate_mean, factorial, is_prime
from my_library.string_utils import reverse_string, count_vowels, capitalize_words

print("=" * 40)
print("Демонстрация работы библиотеки my_library")
print("=" * 40)

print("\n--- Математические функции ---")
numbers = [10, 20, 30, 40, 50]
print(f"Среднее значение {numbers}: {calculate_mean(numbers)}")
print(f"Факториал 6: {factorial(6)}")
print(f"Число 17 простое? {is_prime(17)}")
print(f"Число 20 простое? {is_prime(20)}")

print("\n--- Функции для работы со строками ---")
text = "Привет мир"
print(f"Исходная строка: {text}")
print(f"Перевернутая строка: {reverse_string(text)}")
print(f"Количество гласных: {count_vowels(text)}")
print(f"С заглавных букв: {capitalize_words(text)}")

print("\n" + "=" * 40)
