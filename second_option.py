import Levenshtein


def open_file(file_name: str):
    with open(file_name, 'r', encoding='utf-8') as file:
        content = file.readlines()
        content = [i.strip() for i in content]
    return content


list_goods = open_file("names_goods.txt")
list_purchases = open_file("names_purchases.txt")
n = len(list_goods)


def create_dict(n: int, my_list):
    my_dict = {}
    for id in range(n):
        my_dict[id + 1] = my_list[id]
    return my_dict


dict_goods = create_dict(n, list_goods)

print(list_purchases)
print(dict_goods)
print()


def select_good_name(my_dict, purchases):
    correct_list = []
    incorrect_list = []
    list_of_goods_dict = list(my_dict.values())
    for name in purchases:
        for value in list_of_goods_dict:
            dist = Levenshtein.distance(name, value)
            if dist == 0:
                correct_list.append(value)
            elif dist == 1:
                incorrect_list.append(value)
            else:
                pass
    return correct_list, incorrect_list


name_list, name_list_wrong = select_good_name(dict_goods, list_purchases)


def select_id(my_dict, list_names):
    correct_list = []
    incorrect_list = []
    pairs_goods = list(my_dict.items())
    for good_name in list_names:
        for pair in pairs_goods:
            id = pair[0]
            if good_name in pair:
                correct_list.append(id)
            else:
                incorrect_list.append(id)
    return correct_list, incorrect_list


id_list, id_list_wrong = select_id(dict_goods, name_list)
id_list = set(id_list)
id_list_wrong = set(id_list_wrong)
id_list_wrong = id_list_wrong - id_list

print(f'id Корректных товаров: {id_list}')
print(f'id Некорректных товаров: {id_list_wrong}')
