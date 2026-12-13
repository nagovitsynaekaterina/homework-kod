'''Задание 1'''
num = int(input('Введите число от 1 до 12: '))
for i in range(1, 11):
    print(num, "*", i, "=", num * i)

'''Задание 2'''
dir = input('В каком направлении вы хотите вести отчёт (прямое или обратное): ').strip().lower()

if dir == 'прямое':
    num = int(input('Введите число: '))
    for i in range(1, num + 1):
        print(i)
elif dir == 'обратное':
    num = int(input('Введите число меньше 20: '))
    if num >= 20:
            print("I don't understand")
    for i in range(20, num - 1, -1):
            print(i)
else:
    print("I don't understand")
    
'''Задание 3'''
num = 0
while num <= 5:
    num = int(input('Your number: '))
print('The last number you entered was a', num)