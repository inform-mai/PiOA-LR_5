import Levenshtein
from random import *


n = int(input("Input count of the goods: "))

dict_goods = {}
for id in range(1, n+1):
    name = input("Input name of the good: ")
    dict_goods[id] = name

print(dict_goods)

list_purchases = []
for i in range(randint(1, n)):
    good_name = input("Input name of the good, that purchased: ")
    list_purchases.append(good_name)

print(list_purchases)

name_list, name_list_wrong = [], []

for names in list_purchases:
    for value in list(dict_goods.values()):
        if Levenshtein.distance(names, value) <= 4:
            name_list.append(names)
        else:
            name_list_wrong.append(names)

print(name_list)
print(name_list_wrong)
def finding_id(list_1, list_2):
    total_array = []
    for names in list_1:
        for pairs in list(list_2.items()):
            if names in pairs:
                total_array.append(list(pairs)[0])
    return total_array

id_list = finding_id(name_list, dict_goods)
id_list_wrong = finding_id(name_list_wrong, dict_goods)

print(id_list)
print(set(id_list_wrong))