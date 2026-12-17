
# Для домашнего задания

# библиотека по погоде с сайта https://openweathermap.org/
# pip install pyowm


# если ошибка или работаете в venv еще
# pip install --upgrade setuptools


from pyowm import OWM



#ключ(api_key) можно получить на https://openweathermap.org/ 
owm = OWM('3b7520cfa14d8220f49bed37a19a7b4d')
mgr = owm.weather_manager()

# можем распечатать все методы которые имеет mgr
print('1 ----------------')
print(dir(mgr))
# можно найти weather_at_place и из названия понять что это метод дает погоду по месту

# пробуем 
w_object = mgr.weather_at_place('Minsk')

# печатаем результат и видим что это объект
print('2 ----------------')
print(w_object)


# смотрим какие методы есть у объекта
print('3 ----------------')
print(dir(w_object)) 

# видим что есть перевод в словарь, а со словарями мы работать умеем
w_dict = w_object.to_dict()

# Печатаем результат ура словарь, из него можем получить все что нам надо
print('4 ----------------')
print(w_dict)
