# def print_text(text: str) -> None: # обов'язковий аргумент text
#     print(text)


# print_text("Hello")


# def sum_numbers(a, b=2) -> None:
#     print(a + b)


# sum_numbers(4, 6)
# sum_numbers(1, 6)
# sum_numbers(1, 6)
# sum_numbers(1, 6)
# sum_numbers(1, 6)
# sum_numbers(1, 6)
# sum_numbers(1, 6)
# sum_numbers(5, 1)

# print()

def conc_text(text_1, text_2) -> None:
    print(text_1 + text_2)


# conc_text(text_2="text-2", text_1="text-1")


def sum_numbers(a, b, c, d):
    print(f"{a = }")
    print(f"{b = }")
    print(f"{c = }")
    print(f"{d = }")



# sum_numbers(1, 2, d=4, c=3)
# sum_numbers(d=4, 1, 2, 3)


def print_fig(a: int, b: int) -> None:
    print("*" * a)
    for _ in range(b-2):
        print("*" + " " * (a - 2) + "*")
    print("*" * a)


# print_fig(8, 10)
# print_fig(3, 3)


def buh_oper(many: float) -> float:
    result = many - 1000 # світло
    result -= 400 # вода
    result -= 1500 # продукти
    return result


# print(buh_oper(5000))
# result = buh_oper(2500)
# print(result)

# print(buh_oper(6475.6))


# Написати функцію, яка приймає список чисел і повертає найбільше число в цьому списку.

# def large_numbers(a, b, c):
#     if a > b and a > c:
#         return f"Найбільше число {a}"
#     elif b > a and b > c:
#         return f"Найбільше число {b}"
#     elif c > a and c > b:
#         return f"Найбільше число {c}"
#     else:
#         return "Всі числа рівні"


# result = large_numbers(5, 2, 3)
# print(result)


def large_numbers(numbers: list) -> None:
    result = 0
    for number in numbers:
        if number > result:
            result = number
    return result


# print(large_numbers([101, 20, 3]))

# Написати функцію, яка приймає список і
# повертає список, який містить тільки
# унікальні елементи вихідного списку

def remove_dublicate(numbers: list) -> None:
    result = []
    for number in numbers:
        if number not in result:
            result.append(number)

    return result


# print(remove_dublicate([1, 1, 1, 2, 10, 10, 5, 3, 3]))


# number = 10
# print(number)
# number = 20
# print(number)
# number += 5
# print(number)

# number = 15
# print(f"Число до функції = {number}")

# def change_number() -> None:
#     global number

#     print(f"Число у функції = {number}")
#     number = 20
#     print(f"Число у функії = {number}")


# change_number()
# print(f"Число після функції = {number}")


global_number = 10


def enclose_scope() -> None:
    enclose_scope = 15

    def local_scope() -> None:
        local_number = 20


# local_scope()
# print()

# import random

# print(random.random())



# def calc(a, b, c=0, d=0, e=0, f=0) -> any:
#     return a + b + c + d + e + f


# sum_numbers = calc()
# print(sum_numbers)


# def calc(*args) -> int:
#     for number in args:
#         result += number


#     return result


# def calc(*args) -> int:
#     return sum(args)


# result = calc(2, 4, 7, 8, 1, 1, 2, 5)
# print(result)
numbers = [2, 4, 7, 8, 1, 1, 2, 5]
# result = calc(numbers)
# print(result)


# def test_func(**kwargs) -> None:
#     print(kwargs)
#     for key, value in kwargs.items():
#         print(f"Зміна під назвою {key} та її значення {value}")


# test_func(a=2, b=5, c=7, d=-5, name="Alex", message="Hello")


# def test_func(a, b, *args, d=8, **kwargs) -> None:
#     pass


# test_func(1, 2, 3, 5)


# Написати функцію, яка приймає список чисел та повертає суму квадратів цих чисел.
# 2^2 + 3^2 + 6^2


# def sum_square_number(numbers: list[int]) -> int:
#     result = 0
#     for number in numbers:
#         if str(number).isdigit():
#             result += number * number

#     return result


# result = sum_square_number([1, 5, 9, "Hello", "p", bool, None, 8, "bye"])
# print(result)


# Написати функцію, яка приймає рядок та повертає його обернений в зворотному порядку.

# def reverse_text(text: str) -> str:
#     return text[::-1]


# Написати функцію, яка приймає число та повертає його факторіал.
# 6! = 6 * 5 * 4 * 3 * 2 * 1

# def factorial(n: int) -> int:
#     result = 1
#     while n > 1:
#         result *= n
#         n -= 1

#     return result


# result =  factorial(1000)
# print(result)

# Написати функцію, яка приймає рядок та повертає True,
# якщо цей рядок є паліндромом, та False у протилежному випадку.


def booking(surname, quantity=2):
    print(f"Клієнт {surname} забронював столик на {quantity} особи.")

booking("Іваненко")
booking("Петренко", 4)