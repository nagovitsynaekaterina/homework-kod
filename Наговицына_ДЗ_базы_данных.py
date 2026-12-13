import sqlite3

with sqlite3.connect("books.db") as db:
    cursor = db.cursor()
    cursor.execute("PRAGMA foreign_keys = ON")

    table_1 = """
    CREATE TABLE IF NOT EXISTS Authors (
        id BIGINT PRIMARY KEY,
        First_Name VARCHAR(50) NOT NULL,
        Last_Name VARCHAR(50) NOT NULL,
        Birth_Year INT,
        Death_Year INT,
        Bio TEXT
    );
    """

    table_2 = """
    CREATE TABLE IF NOT EXISTS Books (
        id BIGINT PRIMARY KEY,
        Title VARCHAR(170) NOT NULL,
        Published_Date INT,
        Author_id BIGINT,
        FOREIGN KEY (Author_id) REFERENCES Authors(id)
    );
    """
    cursor.execute(table_1)
    cursor.execute(table_2)

    authors = [
        (1, "Александр", "Пушкин", 1799, 1837, "Очень-очень великий русский пиисатель"),
        (2, "Фёдор", "Достоевский", 1821, 1881, "Очень великий русский писатель"),
        (3, "Лев", "Толстой", 1828, 1910, "Великий русский писатель"),
        (4, "Антон", "Чехов", 1860, 1904, "Руссский пиатель"),
        (5, "Макс", "Фрай", 1965, 0000, "Псевданим российской писательницы Светланы Мартинчик"),
    ]
    cursor.executemany("INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);", authors)

    books = [
        (1, "Евгений Онегин", 1833, 1),
        (2, "Капитанская дочка", 1836, 1),
        (3, "Преступление и наказание", 1866, 2),
        (4, "Идиот", 1869, 2),
        (5, "Война и мир", 1869, 3),
        (6, "Анна Каренина", 1878, 3),
        (7, "Три сестры", 1900, 4),
        (8, "Вишнёвый сад", 1904, 4),
        (9, "Простые волшебные вещи", 1997, 5),
        (10, "Власть несбывшегося", 1998, 5),
    ]
    cursor.executemany("INSERT OR IGNORE INTO Authors VALUES (?, ?, ?, ?, ?, ?);", authors)
    cursor.executemany("INSERT OR IGNORE INTO Books VALUES (?, ?, ?, ?);", books)
    db.commit()


    def show_authors():
        results_authors = cursor.execute("SELECT * FROM Authors;")
        for result in results_authors:
            print(result)


    def show_books():
        results_books = cursor.execute("SELECT * FROM Books;")
        for result in results_books:
            print(result)


    def add_author():
        author_id = int(input("Введите id автора: "))
        first_name = input("Введите имя: ")
        last_name = input("Введите фамилию: ")
        birth_year = int(input("Введите год рождения: "))
        death_year = input("Введите год смерти (или оставьте поле пустым): ")
        bio = input("Введите краткую биографию: ")

        if death_year == "":
            death_year = None
        else:
            death_year = int(death_year)

        cursor.execute(
            "INSERT INTO Authors VALUES (?, ?, ?, ?, ?, ?);",
            (author_id, first_name, last_name, birth_year, death_year, bio)
        )
        db.commit()
        print("Автор добавлен")


    def add_book():
        book_id = int(input("Введите id книги: "))
        title = input("Введите название книги: ")
        published_date = int(input("Введите год публикации: "))
        author_id = int(input("Введите id автора: "))

        cursor.execute(
            "INSERT INTO Books VALUES (?, ?, ?, ?);",
            (book_id, title, published_date, author_id)
        )
        db.commit()
        print("Книга добавлена")

    print("Меню программы:\n 1 Отобразить данные об авторах\n 2 Отобразить данные о книгах\n 3 Добавить нового автора\n 4 Добавить новую книгу\n\n")

    vybor = input("Введите число от 1 до 4: ")

    if vybor == "1":
        show_authors()
    elif vybor == "2":
        show_books()
    elif vybor == "3":
        add_author()
    elif vybor == "4":
        add_book()
    else:
        print("Попробуйте ещё раз")

db.close()