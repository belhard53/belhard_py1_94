# p = print
# print = 123
# p('hello')


# len() # пайтоновские функции
# sum()
# map()




# def print1(text: str, num: int = 1, flag: bool = True, end = ' '):
#     '''
#     Моя первая функция
#     '''
    
#     for i in range(num):
#         print(text, end=end)
#         if flag:
#             print('ok')


# # print('hello')
# print1('python', 1)
# print('-'*50)
# print1('python123', 8)
# print('-'*50)
# print1(3, 'hello') # позиционные аргументы
# print1(num=3, text='hello') # именованные аргументы
# print('-'*50)

# print1('hello', 1, False)
# print1('hello', flag=False)
# print1('hello', flag=False, end='----')

# ---------------------------------------------



# def add(a, b):       
#     res = a + b    
#     return res # завершает функцию
#     print(123) # никогда не выполнится

# получаем значение из функции пайтона
# print(len('hello'))
# a = len('hello')    

# точно так же получаем значение из своей функции    
# print(add(2, 3))
# a = add(5, 7)


# # --- проверка и ошибки --------------------------

# def s1(a: int, b: int) -> int:    
#     if isinstance(a, int) and isinstance(b, int):
#         # ss = a * b
#         # return ss
#         # или так
#         return a * b

      # Если return не будет функция вернет - None 
#     # return 'err'
    
    

# a = s1(1, 2)
# if not a is None or a != 'err:
#     print(a)
# else:
#     print('errrrrr')
    
    
def s1(a: int, b: int) -> int:    
    if isinstance(a, int) and isinstance(b, int):
        # ss = a*b
        # return ss
        # или так
        return a*b
    
    raise TypeError("Неправильный тип")

# s1('1', '2')    # ошибка и программа прерывается

try:
    s = s1(4, "5") # ошибка перехватывается и программа не останавливается
except Exception as e:
    print(f"---err---\n{e}") # если ошибка код переходит в Except
else:
    print(s)



# сами формируем возврат и текст ошибки
# def s1(a: int, b: int) -> tuple[int, str]:
#     err = ''
#     s1 = 0
#     if isinstance(a, int) and isinstance(b, int):
#         s1 = a*b        
#     else:
#         err = 'err type'
#     return s1, err
    
# # res = s1(1, 'ds')
# res, err = s1(1, 'ds')
# if err:
#     print(f'Ошибка {err}')    
    

# # ------------- 
# def max_n(a, b):
#     return a if a > b else b

# a1, a2, a3 = 5, 4, 2
# print(max_n(max_n(a1, a2), a3))
    
    
    