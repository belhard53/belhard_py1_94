from pprint import pprint

# a = []
# for i in range(1, 11):
#     b = i**2
#     a.append(b)
    
# print(a)    

# b = [i**2 for i in range(1, 11)]
# print(b)

# b = [input(f'qqq{i}') for i in range(1, 11)]
# print(b)

# b = [i**2 for i in range(1, 11) if i % 2 == 0]
# print(b)

# a = ['qqq', 'wwww', 'eee']
# b = [i*2 for i in a if len(i) == 3]
# print(b)


# b = [i**(2 if i%2==0 else 3) for i in [1, 4, 30, 22, 2] if i < 5]
# b = [(i, i**(2 if i%2==0 else 3)) for i in [1, 4, 30, 22, 2] if i < 5]
# print(b)



# users = [
#     {"name": "Vasya1", "login": "vvasiiiia",  "age": 23},
#     {"name": "Vasya2", "login": "vvasiiiia",  "age": 23},
#     {"name": "Vasya3", "login": "vva@siiiia!",  "age": 23},
#     {"name": "Vasya4asas", "login": "vvasiiiia",  "age": 12},
#     {"name": "Vasya5", "login": "vvasiiiia!",  "age": 23},
#     {"name": "Vasya6", "login": "vv#asiiiia",  "age": 12},
#     {"name": "Vasya7", "login": "vvasiiiia",  "age": 23},
#     {"name": "Vasya8", "login": "vvasiiiia!",  "age": 23}
# ]

# users2 = [user for user in users if user['age'] > 18]
# users2 = [[user['name'], user['age']] for user in users]
# pprint(users2)

# user1 = [char.lower()+"-" for char in [user['name']
#                           for user in users if user['age'] == 12]]

# print(user1)

# -----------------------------
# Все пары чисел из двух списков
# a = [1, 2, 3]
# b = ['a', 'b']

# pairs = [(x, y) for x in a for y in b]
# print(pairs)

# -----------------------
# словари
# users4 = {user['name']:user['age'] for user in users}
# pprint(users4)




# тесты
import timeit

numbers = list(range(1_000_000))


def for_loop():
    result = []
    for n in numbers:
        if n % 2 == 0:
            result.append(n)
    return result


def comprehension():
    return [n for n in numbers if n % 2 == 0]

print("for:", timeit.timeit(for_loop, number=30))
print("comp:", timeit.timeit(comprehension, number=30)) #чуть быстрее

