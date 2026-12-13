"""Задание 1"""
name = input('Введите своё имя и фамилию: ').strip()
print(f'Hello {name}')
"""Задание 2"""
day = int(input('Введите количество дней: '))
hour = day * 24
minute = hour * 60
second = minute * 60
print(f'В {day} днях {hour} часов, {minute} минут, {second} секунд')
"""Задание 3"""
stroka = input('Введите первую строку стихотворения: ').strip()
length = len(stroka)
print(f'Длина строки: {length}')
start = int(input('Введите начальную позицию строки: ').strip())
end = int(input('Введите конечную позицию строки: ').strip())
start = start - 1
print(start, end)
diaposon = stroka[start:end]
print(f'Ваша часть строки: {diaposon}')