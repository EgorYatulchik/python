# name = '\'\Н\а\з\в\а \к\о\мпанії ім\'я з\\t апос\\nтрофом"'

# name = name.replace('а', 'б').replace('\\t', '').replace('\\n', '')

# print(name)

# my_string = """"asdsadasd
# dasdawd
# awdaddawd"""

# my_string = "asdsadasd"\
# "dasdawd"\
# "awdaddawd"

# print(my_string)

# my_string = "Hello world"
# my_string = str(my_string)
# print(type(my_string))

# number = 10
# text = "Мій вік"
# new_string = text + " = " + str(number)
# print(new_string)

# my_list = [1, 5, 6, 7]
# for i in my_list:
#     print("el of list", i)

# my_string = str(my_list)
# for char in my_string:
#     print("el of string", char)

# new_list = list(my_string)
# print(new_list)



# my_string = "Hello world!"
# print(my_string[2:-3])
# my_string_copy = my_string[:]
# my_string_copy = my_string

# count = 100

# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# my_char = "-" * count
# print(my_char)

# my_string = "Hello"
# repl_string = my_string * 20
# print(repl_string)

# Створіть програму, яка приймає від користувача два рядки та виводить повідомлення, де більше символів.
# string_1 = input("Введіть перший рядок: ")
# string_2 = input("Введіть другий рядок: ")

# if len(string_1) > len(string_2):
#     print("Перший рядок довший")
# elif len(string_2) > len(string_1):
#     print("Другий рядок довший")
# else:
#      print("Рядки однакової довжини")

# Написати програму, яка зчитає 3 числа (a, b, c)
# та порахує скільки чисел лежить між “a” i “b”, які діляться на “с”
# a = (input("Введіть початок проміжку: "))
# b = (input("Введіть кінець проміжку: "))
# c = (input("Введіть дільник: "))

# count = 0
# numbers = []
# for i in range(a, b+1):
#     if i % c == 0:
#         count += 1
#         numbers.append(i)

# message = f"Така к-ть чисел ділиться на число {c} у проміжку від {a} до {b}: {count}.\nА саме: {numbers}"
# print(message)




# Потрібно написати програму, що верифікує пароль
# Умовами верифікації є:
#  - довжина більше 6 символів;
#  - містить хоча б одну цифру, але не лише цифри;
#  - якщо пароль довший за 9 - попередня умова (про цифри) не вимагається;
#  - рядок не повинен містити слово "password" в жодному регістрі

password = input("Введіть свій пароль: ")
if len(password) <= 6:
    print("Парль зандто короткий")
    quit()

if "pasword" in password.lower():
    print("Не можна викоростовувати слово pasword у паролях")
    quit()

    if len(password) > 9:
        print("Такий пароль підходит")
        quit()

    is_digit = False
    is_char = False
    for char in password:
        if char.isdigit():
            is_digit = True
        else:
            is_char = True

        if is_char and is_digit:
            print("Такий пароль підходит")
            quit()


    print("Такий пароль не відповідає вимогам")