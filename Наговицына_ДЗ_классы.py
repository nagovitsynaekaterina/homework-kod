'''Задание 1'''
class Book():
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = int(year)
        print(f"Книга: {title} \n  Автор: {author} \n Год публикации: {year} \n")
    def get_age (self):
        public = 0
        public = 2026 - self.year
        print(f"{public} год со дня публикации книги {self.title}")

book1 = Book('1986', 'Джордж Оруел', '1949')
book2 = Book('Сумерки', 'Стефани Майер', '2005')

age1 = book1.get_age()
age2 = book2.get_age()

'''Задание 2'''
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    def describe_restaurant(self):
        print(f"Название: {self.restaurant_name}")
        print(f"Кухня: {self.cuisine_type}")
    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт! Добро пожаловать!")

restaurant1 = Restaurant("Такояки", "японская")
info1 = restaurant1.describe_restaurant()
info2 = restaurant1.open_restaurant()

'''Задание 3'''
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        area_r = self.width * self.height
        print(f"Площадь прямоугольника: {area_r}")
        return area_r

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        area_c = 3.14159 * self.radius ** 2
        print(f"Площадь круга приблизительно: {area_c}")
        return area_c

rectangle_1 = Rectangle(4, 6)
rectangle_2 = Rectangle(2, 5)
circle_1 = Circle(5)
circle_2 = Circle(7)

rectangle_area = rectangle_1.area()
rectangle_area = rectangle_2.area()
circle_area = circle_1.area()
circle_area = circle_2.area()