import sys
import string
from functools import reduce
import math


# Задание 1
def first_task():
    numbers = [2, 10, 18, 22, -3, 8, 17, 9, 36, 4]

    # Задание 1.1
    less_than_five = list(filter(lambda x: x < 5, numbers))
    print(less_than_five)

    # Задание 1.2
    divided_by_two = list(map(lambda x: x / 2, numbers))
    print(divided_by_two)

    # Задание 1.3
    filtered_numbers = filter(lambda x: x > 17, numbers)
    result = list(map(lambda x: x / 2, filtered_numbers))
    print(result)

    # Задание 1.4
    divisible_by_nine = filter(lambda x: x % 9 == 0, range(10, 100))
    squared_numbers = map(lambda x: x ** 2, divisible_by_nine)
    total_sum = sum(squared_numbers)

    print(total_sum)


# Задание 2
def factorials(n):
    current_factorial = 1
    for i in range(1, n + 1):
        current_factorial *= i
        yield current_factorial


# Задание 3
def square_fibonacci(n):
    a, b = 1, 1

    for _ in range(n):
        yield a ** 2
        a, b = b, a + b


# Задание 4
def russian_generator():
    # Взятие числового значения символа в Unicode
    start_code = ord('а')
    end_code = ord('я')

    for code in range(start_code, end_code + 1):
        char = chr(code)
        yield char

        # Код буквы "ё" не в диапазоне кодов остальных букв, вручную вставляем её после "е"
        if char == 'е':
            yield 'ё'


# Задание 5
def fifth_task():
    alphabet_gen = (chr(i) for i in range(ord('а'), ord('я') + 1))
    return alphabet_gen


# Задание 6
def arithmetic_operation(operation):
    operations = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b
    }

    return operations[operation]


# Задание 7
def same_by(characteristic, objects):
    unique_values = set(map(characteristic, objects))

    return len(unique_values) <= 1


# Задание 8
def print_operation_table(operation, num_rows=9, num_columns=9):
    for i in range(1, num_rows + 1):
        row_values = [operation(i, j) for j in range(1, num_columns + 1)]

        print(*row_values, sep='\t')


# Задание 9
def ask_password(login, password, success, failure):
    # Приводим логин и пароль к нижнему регистру
    login = login.lower()
    password = password.lower()

    # Множество гласных букв
    vowels = {'a', 'e', 'i', 'o', 'u', 'y'}

    # Проверка, что в пароле ровно 3 гласные буквы
    vowels_count = sum(1 for char in password if char in vowels)
    is_vowels_correct = (vowels_count == 3)

    # Проверка, что порядок и количество согласных совпадают
    login_consonants = [char for char in login if char not in vowels and char.isalpha()]
    password_consonants = [char for char in password if char not in vowels and char.isalpha()]

    is_consonants_correct = (login_consonants == password_consonants)

    # Вызов коллбэков
    if is_vowels_correct and is_consonants_correct:
        success(login)
    elif not is_vowels_correct and is_consonants_correct:
        failure(login, "Wrong number of vowels")
    elif is_vowels_correct and not is_consonants_correct:
        failure(login, "Wrong consonants")
    else:
        failure(login, "Everything is wrong")


def main_ninth(login, password):
    def on_success(user_login):
        print(f"Привет, {user_login}!")

    def on_failure(user_login, error_message):
        print(f"Кто-то пытался притвориться пользователем {user_login}, "
              f"но в пароле допустил ошибку: {error_message.upper()}.")

    ask_password(login, password, on_success, on_failure)


# Задание 10
def tenth_task():
    words = input().split()
    sorted_words = sorted(words, key=str.lower)

    print(" ".join(sorted_words))


# Задание 11
def eleventh_task():
    numbers = [int(x) for x in input().split()]
    sorted_numbers = sorted(numbers, key=lambda x: abs(x), reverse=True)

    print(*sorted_numbers)


# Задание 12
def twelfth_task(points):
    sorted_points = sorted(
        points,
        key=lambda p: (p[0] ** 2 + p[1] ** 2, p[0], p[1])
    )

    return sorted_points


# Задание 13
def thirteenth_task():
    print(any(x == '0' for x in sys.stdin.read().split()))


# Задание 14
def fourteenth_task():
    words = sys.stdin.read().split()
    first_occurrences = {}
    punctuation_to_strip = string.punctuation

    for index, word in enumerate(words):
        clean_word = word.strip(punctuation_to_strip)

        if clean_word and clean_word[0].isupper():
            if clean_word not in first_occurrences:
                first_occurrences[clean_word] = index

    sorted_words = sorted(first_occurrences.keys())

    for word in sorted_words:
        print(f"{first_occurrences[word]} - {word}")


# Задание 15
def fifteenth_task():
    lines_list = [line.strip() for line in sys.stdin]
    min_word = reduce(lambda x, y: x if x < y else y, lines_list)

    print(min_word)


# Задание 16
def sixteenth_task():
    numbers = (int(x) for x in sys.stdin.read().split())
    result = reduce(math.gcd, numbers)
    print(result)


# Задание 17
def check_password(func):
    def wrapper(*args, **kwargs):
        entered_password = input("Введите пароль: ")

        if entered_password == "password":
            return func(*args, **kwargs)
        else:
            print("В доступе отказано")
            return None

    return wrapper


# Задание 18
def check_password_generator(correct_password):
    def decorator(func):
        def wrapper(*args, **kwargs):
            entered_password = input("Введите пароль: ")

            if entered_password == correct_password:
                return func(*args, **kwargs)
            else:
                print("В доступе отказано")
                return None

        return wrapper

    return decorator


# Задание 19
def cached(func):
    cache = {}

    def wrapper(*args, **kwargs):
        key = (args, frozenset(kwargs.items()))

        if key not in cache:
            cache[key] = func(*args, **kwargs)

        return cache[key]

    return wrapper


def main():
    print("Задание 1:")
    first_task()

    print("Задание 2:")
    print(*factorials(7))

    print("Задание 3:")
    print(*square_fibonacci(7))

    print("Задание 4:")
    print(*russian_generator())

    print("Задание 5:")
    print(*fifth_task())

    print("Задание 6:")
    operation = arithmetic_operation('+')
    print(operation(1, 4))
    operation = arithmetic_operation('*')
    print(operation(1, 4))

    print("Задание 7:")
    values = [0, 2, 10, 6]
    if same_by(lambda x: x % 2, values):
        print('same')
    else:
        print('different')

    print("Задание 8:")
    print_operation_table(lambda x, y: x * y)

    print("Задание 9:")
    main_ninth("anastasia", "nsyatos")
    main_ninth("eugene", "aanig")
    ask_password("anastasia", "nsyatos", lambda login: print('super'), lambda login, err: print('bad'))

    print("Задание 10:")
    tenth_task()

    print("Задание 11:")
    eleventh_task()

    print("Задание 12:")
    coordinates_list = [(3, 4), (-3, 4), (5, 0), (0, 5), (0, 0), (1, 1)]
    print(twelfth_task(coordinates_list))

    print("Задание 13:")
    thirteenth_task()

    print("Задание 14:")
    fourteenth_task()

    print("Задание 15:")
    fifteenth_task()

    print("Задание 16:")
    sixteenth_task()

    print("Задание 17:")

    @check_password
    def protected_function():
        return ":)"

    print(protected_function())

    print("Задание 18:")

    @check_password_generator("qwerty123")
    def very_protected_function():
        return ":("

    print(very_protected_function())

    print("Задание 19:")

    @cached
    def fib(n):
        if n == 1 or n == 2:
            return 1
        else:
            return fib(n - 1) + fib(n - 2)

    print(fib(9))


main()
