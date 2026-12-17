# my_string = " \t\r   дужЕ чУдовА Погода сьогодні!!!  \n  q"

# count = my_string.count("!")#, 6, 20)
# print(count)

# clean_text = my_string.strip("q")
# clean_text = my_string.strip(" \n!\t\rq")
# new_string = clean_text.capitalize()

# new_string = my_string.strip(" \n!\t\rq").capitalize()

# new_string = my_string.title()
# new_string = my_string.swapcase()
# print(new_string)


# my_string = " \t\r   дужЕ чУдовА      Погода сУьогодні!!!  \n  q"

# position = my_string.find("У", 13, 20)
# position = my_string.rfind("У")
# print(position)

# strings = my_string.split()
# strings = my_string.split(" ")
# print(strings)

# new_string = "|".join(strings)
# print(new_string)

# my_string = " \t\r   дужЕ чУдовА      Погода сУьогодні!!!  \n  q"

# new_string = my_string.replace("у", "З", count=3)
# print(new_string)


# count_1 = 5
# name_1 = "Алекс"
# my_string = f"Мене звати {name}, мені {count} р"

# my_string = "Мене звати {name}, мені {count} р".format(name=name_1, count=count_1)
# my_string = "Мене звати {}, мені {} р".format(name_1, count_1)
# my_string = "Мене звати {1}, мені {0} р".format(name_1, count_1)
# my_string = "Мене звати %s, мені %d р".format(name_1, count_1)
# print(my_string)



# --------------------------------------------------
# |  №  |Товар               | Кількість|  Вартість|
# --------------------------------------------------
# |  0  |Апельсин            |         6|        15|
# |  1  |Лимон               |         8|       367|
# |  2  |Картопля            |        10|        80|
# --------------------------------------------------


# delimeter = "-" * 20
# template = "|{:5}|{:<15}|{:<10}|{:>10}"
# head = ["№", "Товар", "Кількість", "Вартість"]
# products = [
#     ["Апельсин", 6, 15],
#     ["Лимон", 8, 367],
#     ["Картопля", 10, 80]
# ]

# print(delimeter)
# print(template.format(head[0], head[1], head[2], head[3]))
# print(delimeter)

# for i, product in enumerate(products):
#     print(template.format(i, product[0], product[1], product[2]))

# print(delimeter)


# print(delimeter)
# print(template.format(*head))
# print(delimeter)

# for i, product in enumerate(products):
#     print(template.format(i, *product))

# print(delimeter)

a = 0.2365
text = "{:0.3}".format(a)
print(text)