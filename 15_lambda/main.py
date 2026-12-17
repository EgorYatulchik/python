# def a_plus_b(a,b) -> any:
#     return a + b


# def a_plus_b(a , b) -> any: return a + b


# a_plus_b(3, 5)


# a_plus_b1 = (lambda a, b: a + b)(3, 5)



# a_plus_b1 = (lambda a, b: a + b)(3, 5)


# func = lambda a, b: a + b
# print(func(4, 3))

# func = lambda a: a**2
# func = lambda a: a*a

# func = lambda a: a ** 3

# func = lambda x, y: (x + y) / 2
# print(func(9, 5))

# def my_func(x, y):
#     return (x + y) / 2

# C + 273 = K

# func = lambda c: c + 273

# Використовуючи теорему Піфагора,
# створіть лямбда-функцію для обчислення довжини гіпотенузи прямокутного трикутника за даними катетами.
# (a^2 + b^2) ^ 0.5
# func = lambda a, b: (a ** 2 + b ** 2) ** .5
# print(func(12, 16))

# import math


# func = lambda a, b: math.sqrt(math.pow(a, 2) + math.pow(b, 2))
# print(func(3, 4))
# math.cos()
# math.sin()
# math.tan()


# Напишіть лямбда-функцію, яка перевіряє,
# чи є одне число кратним іншому, і перевірте її для різних пар чисел.
# func = lambda a, b: a % b == 0
# print(func(12, 3))

# Створіть лямбда-функцію для перевірки, чи є заданий рік високосним.
# Високосний рік ділиться на 4, але якщо він ділиться на 100, то має ділитися і на 400.

# func = lambda a: a % 400 == 0 if a % 100 == 0 else a % 4 == 0
# print(func(20200))


# Напишіть лямбда-функцію для визначення максимального з трьох чисел.
# func = lambda a, b: a if a > b else b
# func = lambda a, b, c: max(a, b, c)
# func = lambda numbers: max(numbers)

# number = [1, 10, 5]
# func = max(number)
# print(func([1, 10, 5]))


year = int(input("Введіть рік: "))

is_leap = lambda year: year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)

if is_leap(year):
    print("Рік високосний")
else:
    print("Рік не високосний")