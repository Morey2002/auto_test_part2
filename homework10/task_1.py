import random
import string

def generate_random_name():
    '''string.ascii_lowercase последовательность латинских букв от a до z
                random.randint генерирует случайное число от 1 до 15'''
    while True:
        # Генерируем первое слово
        word1 = ''.join(
            random.choices(string.ascii_lowercase, k=random.randint(1, 15))
        )
        # Генерируем второе слово
        word2 = ''.join(
            random.choices(string.ascii_lowercase, k=random.randint(1, 15))
        )
        yield f"{word1} {word2}"

gen = generate_random_name()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))