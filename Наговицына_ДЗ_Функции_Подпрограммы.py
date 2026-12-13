def number ():
    num = int(input ('Введите число: '))
    return num
def perebor (num):
    for i in range (1, num + 1):
        print(i)
max_number = number()
perebor(max_number)