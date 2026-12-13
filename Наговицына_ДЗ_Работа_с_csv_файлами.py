'''1'''
fileNum = open('Numbers.txt', 'w') 
fileNum.write('12,23,35,55,87')
fileNum.close()

'''2+3'''
import csv
file =  open('Books.csv', 'w', newline='')
Names = ['Книга', 'Автор', 'Год выпуска']
writer = csv.DictWriter(file, fieldnames=Names)
writer.writeheader() 

data = [
    {'Книга': 'Слушай песню ветра', 'Автор': 'Харуки Мураками', 'Год выпуска': 1979},
    {'Книга': 'Пинбол 1973', 'Автор': 'Харуки Мураками', 'Год выпуска': 1980},
    {'Книга': 'Любимый спутник', 'Автор': 'Харуки Мураками', 'Год выпуска': 1999}
]

writer.writerows(data)
file.close()

file = open('Books.csv', 'a', newline='')
Names = ['Книга', 'Автор', 'Год выпуска']
writer = csv.DictWriter(file, fieldnames=Names)

new_book = input('Введите книгу: ')
new_author = input('Введите автора: ')
new_year = input('Введите год выпуска: ')
data = [{'Книга': new_book, 'Автор': new_author, 'Год выпуска': new_year}]
writer.writerows(data)
file.close()

file =  open('Books.csv', 'r')
for row in file:
    print(row)
file.close()