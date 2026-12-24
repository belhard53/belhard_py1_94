print(1)
a = [1, 2, 3]
b = {1: 11}

try:
    # print(1/0)       # ZeroDivisionError → «деление на ноль»
    # print(a[4])      # IndexError → «нет в списке»
    # print(a[1])      # 2 → ошибки нет → сработает else
    # print(b[2])      # KeyError → не пойман явно → попадёт в Exception
    print(с)           # NameError → не пойман явно → попадёт в Exception

except IndexError:                      # ловит только IndexError
    print("нет в списке")

except ZeroDivisionError:               # ловит только ZeroDivisionError
    print("деление на ноль")

except Exception as e:                  # ловит ВСЁ остальное (KeyError, NameError, ...)
    print('error')
    print(1111, e)                      # сообщение ошибки, например: name 'с' is not defined
    print(2222, e.__class__.__name__)   # имя класса: NameError / KeyError / ...

else:
    print("все ok")                     # выполнится, ТОЛЬКО если в try не было ошибки

finally:
    print("финал")                      # выполнится ВСЕГДА — и при ошибке, и без неё



# ============================================================
# ПОРЯДОК EXCEPT — важен
# ============================================================
# Python проверяет except сверху вниз и выполняет ПЕРВЫЙ подходящий.
# Если поставить Exception первым — до IndexError дело не дойдёт.
#
# try:
#     ...
# except IndexError:
#     ...
# except Exception:      ← сюда попадёт всё, что не IndexError
#     ...




print(2)