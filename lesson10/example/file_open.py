import os

# f = open('test1.txt', 'w', encoding='utf-8')
# f.write('Hello')
# f.close()

BASE_DIR = os.path.dirname(__file__)
file_name = os.path.join(BASE_DIR, "test3.txt")

# with open('d:\\tetst\\test1.txt', 'w', encoding='utf-8') as f:
# with open('test1.txt', 'w', encoding='utf-8') as f:
# with open(r'D:\Teacher\BelHard\start_94\github\belhard_py1_94\lesson10\example\test1.txt', 'w', encoding='utf-8') as f:
# with open(file_name, 'w', encoding='utf-8') as f:
#     f.write('Hello')
    
# with open(file_name, 'a', encoding='utf-8') as f:    
#     f.write('Hello\n')
    
with open(file_name, 'r', encoding='utf-8') as f:    
    # data = f.read()
    # data = f.read(1)
    # data = f.readlines()
    # print(data)
    
    for line in f:
        print(line.replace('\n', ""))
        
print(123)





