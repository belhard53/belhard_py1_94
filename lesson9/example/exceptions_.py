# ============================================================
# КЛАССЫ ОШИБОК (ИСКЛЮЧЕНИЙ) В PYTHON
# ============================================================
# Все ошибки — это объекты классов. Иерархия:
#   BaseException
#     ├── Exception          ← почти всё, что мы ловим
#     │     ├── ArithmeticError
#     │     │     └── ZeroDivisionError
#     │     ├── LookupError
#     │     │     ├── IndexError
#     │     │     └── KeyError
#     │     ├── ValueError
#     │     ├── TypeError
#     │     ├── NameError
#     │     ├── AttributeError
#     │     ├── ImportError
#     │     ├── FileNotFoundError
#     │     └── ...
#     ├── KeyboardInterrupt  ← Ctrl+C
#     └── SystemExit         ← sys.exit()
#
# Ловить лучше конкретные классы, а не всё подряд через Exception.


# ============================================================
# 1. ZeroDivisionError — деление на ноль
# ============================================================
try:
    x = 10 / 0
except ZeroDivisionError as e:
    print("ZeroDivisionError:", e)      # division by zero


# ============================================================
# 2. IndexError — индекс за пределами списка/строки
# ============================================================
a = [1, 2, 3]
try:
    print(a[5])
except IndexError as e:
    print("IndexError:", e)             # list index out of range


# ============================================================
# 3. KeyError — ключа нет в словаре
# ============================================================
d = {"name": "Vasya"}
try:
    print(d["age"])
except KeyError as e:
    print("KeyError:", e)               # 'age'


# ============================================================
# 4. ValueError — значение не подходит (тип верный, но значение нет)
# ============================================================
try:
    x = int("abc")                      # "abc" — строка, но не число
except ValueError as e:
    print("ValueError:", e)             # invalid literal for int() with base 10: 'abc'

try:
    x = int("10")                       # ✅ работает
except ValueError:
    pass


# ============================================================
# 5. TypeError — неверный тип
# ============================================================
try:
    x = "abc" + 5                       # строку и число сложить нельзя
except TypeError as e:
    print("TypeError:", e)              # can only concatenate str (not "int") to str

try:
    len(123)                            # у числа нет длины
except TypeError as e:
    print("TypeError:", e)              # object of type 'int' has no len()


# ============================================================
# 6. NameError — имя не определено
# ============================================================
try:
    print(unknown_var)
except NameError as e:
    print("NameError:", e)              # name 'unknown_var' is not defined


# ============================================================
# 7. AttributeError — у объекта нет такого атрибута/метода
# ============================================================
s = "hello"
try:
    s.append("!")                       # у строки нет append
except AttributeError as e:
    print("AttributeError:", e)         # 'str' object has no attribute 'append'


# ============================================================
# 8. ImportError / ModuleNotFoundError — модуль не найден
# ============================================================
try:
    import nonexistent_module
except ModuleNotFoundError as e:
    print("ModuleNotFoundError:", e)    # No module named 'nonexistent_module'


# ============================================================
# 9. FileNotFoundError — файл не найден
# ============================================================
try:
    open("no_such_file.txt")
except FileNotFoundError as e:
    print("FileNotFoundError:", e)      # [Errno 2] No such file or directory: 'no_such_file.txt'


# ============================================================
# 10. SyntaxError — ошибка в самом коде (ловится редко, обычно до запуска)
# ============================================================
# try:
#     eval("1 +")
# except SyntaxError as e:
#     print("SyntaxError:", e)          # invalid syntax


# ============================================================
# 11. KeyboardInterrupt — Ctrl+C (НЕ наследуется от Exception!)
# ============================================================
# try:
#     while True:
#         pass
# except KeyboardInterrupt:
#     print("Остановлено пользователем")


# ============================================================
# 12. RecursionError — слишком глубокая рекурсия
# ============================================================
def infinite():
    return infinite()

try:
    infinite()
except RecursionError as e:
    print("RecursionError:", e)         # maximum recursion depth exceeded


# ============================================================
# КАК ВЫВЕСТИ КЛАСС ОШИБКИ
# ============================================================
try:
    x = 1 / 0
except Exception as e:
    print(type(e))                      # <class 'ZeroDivisionError'>
    print(type(e).__name__)             # ZeroDivisionError
    print(e.__class__.__name__)         # ZeroDivisionError
    print(str(e))                       # division by zero



