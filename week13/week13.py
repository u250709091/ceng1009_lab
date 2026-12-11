# ---------------- EXERCİSE ---------------- #

# ages = {"Ayşe": 20, "Can": 19, "Zeynep": 21}
#
# empty = {}
# print(ages)
# print(len(ages))
# print(ages["Ayşe"])

# for key in ages.keys():
#     print(key)
# for value in ages.values():
#     print(value)

# for key, value in ages.items():
#     print(key, value)


# ages[0] = "Onur"
#
# ages["Mehmet"] = 30
# print(ages["Mehmet"])
#
# for key, value in ages.items():
#     print(key, value)



# fruits = ["elma", "armut", "elma", "muz","elma", "muz"]
#
# counts = {}
#
# for fruit in fruits:
#     if fruit in counts:
#         counts[fruit] += 1
#     else:
#         counts[fruit] = 1
#
# print(counts)


# ---------------- EXERCİSE 1 ---------------- # sınavda gelebilirrrr

# def letterTable(text):
#     alphabet = "abcdefghijklmnopqrstuvwxyz"
#     count = {}
#     for ch in text.lower():
#         if ch in alphabet:
#             if ch in count:
#                 count[ch] += 1
#             else:
#                 count[ch] = 1
#
#     for letter in sorted(count):
#         print(letter, count[letter])
#
# sentence = input("Enter a sentence: ")
# letterTable(sentence)

# def letterTable(text):
#     text = text.lower()
#     for letter in "abcdefghijklmnopqrstuvwxyz":
#         n = text.count(letter)
#         if n > 0:
#             print(letter,n)
#
# letterTable("ThiS is String with Upper and lower case Letters")

# ---------------- EXERCİSE 2 ---------------- #


# def  add_fruit(inventory, fruit, quantity=0):
#     if fruit in inventory:
#         inventory[fruit] += quantity
#     else:
#         inventory[fruit] = quantity
#
# new_inventory = {}
# add_fruit(new_inventory,'strawberries',10)
# print("strawberries" in new_inventory)
# print(new_inventory)
# add_fruit(new_inventory,'strawberries',25)
# print(new_inventory)
# add_fruit(new_inventory,'bananas')
# for key, value in new_inventory.items():
#     print(key, value)


# ---------------- EXERCİSE 3 ---------------- #

# def translator(sentence):
#     pirate = {"sir": "matey", "hotel": "fleabag inn",
#               "student": "swabbie", "boy": "matey",
#               "madam": "proud beauty", "professor": "foul blaggart",
#               "hello": "avast", "students": "swabbies"}
#
#     result = []
#     for word in sentence.split():
#         if word in pirate:
#             result.append(pirate[word])
#         else:
#             result.append(word)
#     return " ".join(result)
#
# print(translator("hello there students"))


# ---------------- EXERCİSE 4 ---------------- #

# grades = {"Ayşe": [85, 92, 78], "Mehmet": [55, 61, 48],
#             "Zeynep": [90, 88, 95], "Can": [70, 65, 80]}
#
#
# def average(scores):
#     total = 0
#     for score in scores:
#         total += score
#     return total / len(scores)
#
# def getGrade(mark):
#     if mark >= 90:
#         return "A"
#     elif mark >= 80:
#         return "B"
#     elif mark >= 70:
#         return "C"
#     elif mark >= 60:
#         return "D"
#     else:
#         return "F"
#
# def reportGrades(grades):
#     for name in grades:
#         avg = average(grades[name])
#         print(name, round(avg, 1), getGrade(avg))
#
# def  topStudents(scores):
#     best = None
#     for name in scores:
#         if best is None or average(scores[name]) > average(scores[best]):
#             best = name
#     return best
#
# reportGrades(grades)
# print(topStudents(grades))




















