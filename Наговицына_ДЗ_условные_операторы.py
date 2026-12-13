'''Задание 1'''
first = int(input('Введите первое число: '))
second = int(input('Введите второе число: '))
if first > second:
    print(second, first)
else:
    print(first, second)

'''Задание 2'''
colour = input('What is your favorite color? ').strip().lower()
if colour == 'red':
    print('I like red too')
else:
    print('I don’t like ', colour, ', I prefer red')