a = "Hello Python"
# a = 'Hello Python'


# a = """
# Hello,  
# Python
# """


# b = '1' + '2'
# c = 1 + 2
# print(b, c)
# b = len(a)
# print(len(a))
# print(len(111))

# "1".
# "".find()
# b = a.find("P")
# print(1, b)
# print(2, a.find("H"))
# print(3, a.find("w"))
# print('P' in a)
# print('W' in a)

# a = "Hello lPython"
# print(4, a.find("l"))
# print(4, a.find("l", 3))
# print(4, a.find("l", 4))

# a = "Python pythoN PYTHON PytHon"
# print('python' in a)
# b = a.lower()
# print('python' in b)
# print(b.count('python'))
# # c = input("...").lower()

# ---------------------------------------------
# split

# a = '1 22 3 455 55'
# b = a.split() # через пробел
# print(b, type(b))
# print(b[3], type(b[3]))
# c = list(map(int, b)) # список из int
# print(c)
# print('--/--'.join(b))
# print(''.join(b))
# print(' '.join(b))
# print(sum(c))
# min()
# max()

# map(str.lower, ['QQ', 'EE'])

# d = list(map(int, input(...).split(',')))

# a, b, c = '1 2 3'.split()
# a, b, c = 1, 2, 3, 4

# a = [1, 2, 3] # список


# -------------------------------
# replace

# a = '**q!we*rt!y**'
# b = a.replace('*', '_').replace('!', "@")
# b = a.replace('*', '')
# print(b)

# # множественная замена подстрок
# a = "Однажды, в студеную зимнюю пору"
# b = a.maketrans({"а":"А","у":"У","и":"И"})
# b = a.translate(b)
# print(b)



# ------------------------------
# срезы

a = '0123456789'
# # a[от:до:шаг]

# print(a[3])
# print(a[-1])
# print(a[-3])
# print(a[2:6])
# print(a[0:6])
# print(a[0:10])
# print(a[:4])
# print(a[3:])
# print(a[3:-1])
# print(a[0:10:2])
# print(a[::2])
# print(a[::-1])
# print(a[-8:-5])
# print(a[-5:-8])
# print(a[-5:-8:-1])

# print(b)



# ----------------------------------
# форматная строка и format

name = "Vasya"
age = 22

template = "Привет я {} мне {} года"

# print("Привет я %s мне %d года" % (name, age))
# print(template.format(name, age))
# print("Привет я {name1} мне {age1} года".format(name1=name, age1=age))
# print("Привет я {1} мне {0} года".format(age, name))

# print(f"Привет я {name} мне {age} года")
# print(f"Привет я {name:*^15} мне {age} года")
# print(f"Привет я {name:*<15} мне {age} года")
# print(f"Привет я {name:*>15} мне {age} года")

# # b = 12_345_678
# b = 12345678
# print(b)

# print(f"Сумма: {b:,}")
# print(f"Сумма: {b:_}")
# print(f"Сумма - {112.12992876:.2f}")


# # можно так же писать скобки внутри
# a = 'hello 1'
# print(f"{a:*{['<','^','>'][len(a)%3]}{len(a*10)}}") # догадайтесь что тут происходит

# print(f"Сумма - {323123:010}") # дополнят нулями до 10 знаков

# print("{}:{:02}:{:02}".format(12, 1, 2)) # время
# print(f"{12}:{1:02}:{2:02}") # время

# print(format(1, "02"))
# print(format("123", "*>15"))

# ----------------------------------------
# кодировки

"hello 1234"


a = b"Hello"
a = "Hello Пайтон 👍".encode('utf-8')
b = a.decode('utf-8')

print(a)
print(b)

# # --------------------
print(ord('A'))
print(chr(65))
print(ord("♌"))
# -----------------------------------------------

# repr() -  возвращает строку, содержащую печатное представление объекта.
# Для строк repr() добавляет кавычки и экранирует специальные символы.
# Для чисел возвращает просто строковое представление числа.
print(repr('Hello'))
print('-------')

#asci() Возвращает читаемую версию объекта, экранируя символы, отличные от ASCII
print(ascii("hello пайтон 👍"))
# Если в строке есть символы, не входящие в стандартную 
#       ASCII-таблицу (например, кириллица, эмодзи и т.д.), 
#       они заменяются на escape-коды вида \x, \u или \U.
# Для ASCII-символов (например, латиница, цифры, основные 
#       знаки препинания) строка возвращается как есть.


# выводим строку, которая содержит Unicode-escape последовательности.
print("\u043f\u0430\u0439\u0442\u043e\u043d \U0001f44d 💜")

# r'''
# \uXXXX - обозначает Unicode-символ с 16-битным кодом (4 hex-цифры)
# \UXXXXXXXX - обозначает Unicode-символ с 32-битным кодом (8 hex-цифр)
# Unicode — это стандарт кодирования символов, который включает 
# в себя символы почти из всех письменных языков мира, а также 
# множество специальных символов

# Чтобы преобразовать строку Unicode в байты, 
# используется метод encode() с указанием кодировки (например, 'utf-8').

# Чтобы преобразовать байты в строку Unicode, 
# используется метод decode().

# '''


# # ------------------------------------------




# a = 'aaa   bbb'.split(' ')
a = 'aaa   bbb'.split()
print(a)


print("0123456789"[3:-2])