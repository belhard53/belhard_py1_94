# def f1(a):
#     b = 1
#     c = a + b
#     return c

# def f2(a):
#     return a*2

# a = f1
# a(5)
# print(a is f1)

# def f3(f):
#     return f(3)

# print(f3(f1))
# print(f3(f2))

# ----------------------------------

def f1(x1, x2):
    c = 1
    def wrapper(a):
        d = a + c + x1 * x2
        return d
    return wrapper

a1 = f1(2, 3)
a2 = f1(5, 6)


print(a1(5))

map(a1, [1, 2, 3])
map(a2, [1, 2, 3])

print(a2.__closure__[0].cell_contents)
print(a2.__closure__[1].cell_contents)
print(a2.__closure__[2].cell_contents)

def print1(a):
    def wrapper(b):
        print(f"{a}{' - ' if a else ''}{b}")
    return wrapper

pr_err = print1("Error")
pr_info = print1("Внимание")
pr = print1("")


pr_err("Пароль неверный") # перед сообщением будет слово Error
pr_info("В пароле должно быть более 7 символов")
pr("Ok")