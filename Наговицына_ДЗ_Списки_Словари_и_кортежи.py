'''Задание 1'''
sport = ['ski', 'football']
newsport = input('What is your favorite sport? ').strip().lower()
sport.append(newsport)
sport.sort()
print(sport)

'''Задание 2'''
town = ('Кызыл', 131981, 97, 'Абакан', 184284, 112, 'Красноярск', 1211756, 375)
print(town[0], '\nНаселение: ', town[1], 'человек', '\nПлощадь: ', town[2], 'км2\n')
print(town[3], '\nНаселение: ', town[4], 'человек', '\nПлощадь: ', town[5], 'км2\n')
print(town[6], '\nНаселение: ', town[7], 'человек', '\nПлощадь: ', town[8], 'км2')

'''Задание 3'''
meal = {}
first = input('Какое у вас первое любимое блюдо? ').strip().lower()
meal[1] = first
second = input('Какое у вас второе любимое блюдо? ').strip().lower()
meal[2] = second
third = input('Какое у вас третье любимое блюдо? ').strip().lower()
meal[3] = third
fourth = input('Какое у вас четвёртое любимое блюдо? ').strip().lower()
meal[4] = fourth

print("1:", meal[1], "\n2:", meal[2], "\n3:", meal[3], "\n4:", meal[4])

noyami = int(input('Блюдо под каким номером ты хочешь убрать? '))
del meal[noyami]
sorted_meal = dict(sorted(meal.items()))

print(sorted_meal)