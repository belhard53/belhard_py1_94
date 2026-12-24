print(1)
a = [1, 2, 3]
b = {1:11}


try:
    # print(1/0)
    # print(a[4])
    # print(a[1])
    # print(b[2])    
    print(с)    

except IndexError:
    print("нет в списке")
    
except ZeroDivisionError:
    print("деление на ноль")
    
except Exception as e:
    print('error')
    print(1111, e)
    print(2222, e.__class__.__name__)
    

    # print(2222, e.with_traceback())
    
else:
    print("все ok")
    
finally:
    print("финал")

print(2)


# while 1:
#     try:
#         a = int(input("..: "))
#         break
#     except:
#         print("error")
    
    
# a = [1, 2, 3]
# n = 4
# if n > len(a):
#     raise IndexError('нет индекса')  # создать ошибку


