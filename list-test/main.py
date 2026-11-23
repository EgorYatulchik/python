# my_empty_list_1 = []
# my_empty_list_2 = list()

# my_list = [1, 5.6, "Привіт світ!!!", True, False, None, [2, 3, 5]]
# numbers = [2, 8, 9, 10, -8]
# words = ["word_1", "word_2"]
# strings = ["Речення-1", "Текст, дуже великий"]

#          0  1  2  3    4
# numbers = [2, 8, 9, 10, -8]
# # print(numbers[-1])

# for number in numbers:
#     print(number)


# students = [
#     ["Alex", "Kondr", 45],
#     ["Іван", "Іванов", 78]
# ]

# # print(students[1][2])
# for student in students:
#     print(student)

#          0  1  2  3    4
# numbers = [2, 8, 9, 10, -8]
# # number = numbers.pop()
# del numbers[3]

# # print(f"Студент № {number} завершив навчання")
# print(f"Новий список студентів: {numbers}")


# Створіть програму, яка приймає список товарів та повертає список,
# в якому кожен елемент дорівнює кількості букв, з яких складається товар.
# products = ["Сіль", "Хліб", "Кава", "Цукор", "Паштет"]
# # numbers_letter_for_products = [4, 4, 4, 5, 6]
# numbers_letter_for_products = []
# for product in products:
#     count_letter = len(product)
#     numbers_letter_for_products.append(count_letter)

# print(numbers_letter_for_products)


# Написати програму, що перевірить чи є щось в списку,
# і якщо є, то виведе кількість елементів у ньому.
# numbers = [2, 8, 9, 10, -8]

# if numbers:
#     print("Числа присутні")


# numbers = []
# if numbers:
#     print("Числа присутні")
# else:
#     print("Числа відсутні")


# numbers = []
# if not numbers:
#     numbers.append(5)

# print(numbers)


# numbers_1 = [5, 1, -8, 1]
# numbers_2 = [0, 6]

# # numbers_3 = numbers_1 + numbers_2
# # numbers_3 = numbers_2 + numbers_1
# # print(numbers_3)

# numbers_1 += [45]
# print(numbers_1)


# Написати програму, яка видалить зі списку 1-й, 3-й і 6-й елементи
#            1  2   3  4  5   6    7
#            0  1   2  3  4   5    6
# numbers_1 = [5, 1, -8, 1, 11, 78, -64]
# numbers_1 = [1, 1, 11, -64]

# del numbers_1[5] # numbers.pop(5)
# del numbers_1[2] # numbers.pop(2)
# del numbers_1[0] # numbers.pop(0)
# print(numbers_1)
# [1, 1, 11, -64]
# [1, -8, 1, 11, 78, -64]

# numbers_1 = [5, 1, -8, 1, 11, 78, -64]

# count_numb = len(numbers_1)
# for i in range(1, count_numb, 2):
#     print(numbers_1[i])


# my_list = [1, 2, 3, 5]
# print(my_list)
# my_list.append(10)
# print(my_list)

# my_string = "lower text"
# print(my_string)
# my_string = my_string.upper()
# print(my_string)

# a = 10
# a += 1
# print(a)

# a = 10

# c = a
# c += 1
# print(f"{c = }")
# print(f"{a = }")

# my_list = [1, 2, 3, [1, 2, 3]]
# my_list_copy = my_list.copy()
# my_list_copy = my_list[:]

# print("До...")
# print(f"{my_list = }")
# print(f"{my_list_copy = }")

# my_list_copy.append(10)

# print("Після...")
# print(f"{my_list = }")
# print(f"{my_list_copy = }")

# my_list = ["перше слово", "друге", " а третє не зрозуміле"]

# my_list = [1, 2, 3]
# element = my_list.pop(0)
# my_list.pop()
# my_list.pop()
# if my_list:
#     my_list.pop()
# del my_list[0]

# my_list.remove(2)
# print(my_list)

# my_list = ["перше слово", "друге", " а третє не зрозуміле"]
# element = " а третє не зрозуміле"
# if element in my_list:
#     my_list.remove(element)

# print(my_list)

# my_list = [1, 2, 3]
# new_list = [4, 5, 6, 7, 8]
# my_string = "Hello word!"

# my_list.append(new_list)
# my_list += new_list
# my_list.extend(new_list)
# my_list.extend(my_string)

# new_list = [4, 5, 6, 7, 8]
# new_el = 10
# new_list.insert(1, new_el)

# new_list.clear()
# new_list = []


# index = my_list.index("друге")

# print(index)



# my_list = [1, 2, 1, 5, 5, 5, 1]
# count = my_list.count(2)

# my_string = "Hello world...."
# count = my_string.count(".")
# print(count)

# my_list.sort(reverse=True)
# sorted_list = sorted(my_list, reverse=True)
# print(sorted_list)

# my_list.reverse()
# my_list = my_list[::-1]
# count_el = len(my_list)
# print(my_list)
# print(count_el)

# my_list = [1, 2, 1, 5, 5, 5, 1]

# for el in my_list:
#     print(el)

# if 5 in my_list:
#     print("10 міститься у списку")
# else:
#     print("Число 10 не знайдено в списку")


# from pprint import pprint


# products = [
#     "Гречка",
#     "Макарони",
#    "Спагеті",
#     "Картопля",
#     "Буряк",
#     "Морква",
#     "Капуста",
#     "Цибуля",
#     "Часник",
#     "Борошно",
#     "Яйця",
#     "Соняшникова олія",
#     "Вершкове масло",
#     "Сіль",
#     "Перець",
#     "Цукор",
#     "Оцет",
#     "Сода",
#     "Чай",
#     "Кава"
# ]

# products_sold = []

# commands = [
#     "1. Показати список наявних товарів",
#     "2. Додати новий товар до списку",
#     "3. Додати список товарів",
#     "4. Видалити товар за ім'ям",
#     "5. Видалити товар за номер",
#     "6. Показати відсортований список товарів за ім'ям",
#     "7. Продати товар",
#     "8. Знайти номер товару за ім'ям",
#     "9. Показати список проданих товарів",
#     "10. Показати історію продажів",
#     "11. Вийти з програми"
# ]

# while True:
#     pprint(commands)
#     comm = input(f"Виберіть дію (цифру) або введіть 'exit' для завершення:\n-> ")
#     if comm.lower() == "exit":
#         print("Дякуємо що були з нами")
#         break

#     if int(comm) <= 0 or int(comm) > len(commands):
#         print("Ви ввели не вірну дію, спробуйте ще раз")
#         input("Натисніть enter для продовження")
#         continue

#     if int(comm) == 1:
#         pprint(products)
#         input("Натисніть enter для продовження")

#     elif int(comm) == 2:
#         new_prod = input("Введи назву товару\n-> ")
#        if new_prod not in products:
#             products.append(new_prod)
#             input(f"Товар '{new_prod}' успішно додано.\nНатисність enter для продовження ")
#         else:
#             input(f"Товар '{new_prod}' вже є у списку.\nНатисність enter для продовження ")

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for i in range(1, len(numbers), 2):
    print(numbers[i])