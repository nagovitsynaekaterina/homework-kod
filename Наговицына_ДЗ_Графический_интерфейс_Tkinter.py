'''Задание 1'''

from tkinter import *

count = 0

def clicked():
    global count
    count += 1
    count_label.config(text=f"Количество нажатий: {count}")


window = Tk()
window.title("Счётчик кликов")
window.geometry("520x350")
window.config(bg="#FCE8F0")

title_label = Label(
    window,
    text="Счётчик кликов",
    font=("Arial", 22, "bold"),
    bg="#FCE8F0",
    fg="#376B4E"
)
title_label.place(x=60, y=35, width=400, height=55)

count_label = Label(
    window,
    text="Количество нажатий: 0",
    font=("Arial", 18, "bold"),
    bg="#E2F5E7",
    fg="#376B4E"
)
count_label.place(x=60, y=120, width=400, height=70)

click_button = Button(
    window,
    text="Жмать сюда",
    font=("Arial", 16, "bold"),
    bg="#A9DEB8",
    fg="#28573C",
    activebackground="#F5B5CE",
    relief="flat",
    command=clicked
)
click_button.place(x=145, y=230, width=230, height=65)

window.mainloop()


'''Задание 2'''

from tkinter import *

def convert_temperature():
    celsius = float(temperature_box.get())
    fahrenheit = celsius * 9 / 5 + 32
    result_label.config(text="Результат: " + str(fahrenheit) + " °F")


window = Tk()
window.title("Конвертер температур")
window.geometry("520x350")
window.config(bg="#FCE8F0")

title_label = Label(window, text="Конвертер температур", font=("Arial", 22),
                    bg="#FCE8F0", fg="#376B4E")
title_label.place(x=40, y=30, width=440, height=55)

label1 = Label(window, text="Температура (°C):", font=("Arial", 14),
               bg="#FCE8F0", fg="#376B4E")
label1.place(x=40, y=120, width=200, height=40)

temperature_box = Entry(window, font=("Arial", 14), bg="#E2F5E7")
temperature_box.place(x=250, y=120, width=220, height=40)

button1 = Button(window, text="Перевести в °F", font=("Arial", 16),
                 bg="#A9DEB8", command=convert_temperature)
button1.place(x=145, y=200, width=230, height=60)

result_label = Label(window, text="Результат:", font=("Arial", 16),
                     bg="#E2F5E7", fg="#376B4E")
result_label.place(x=60, y=280, width=400, height=45)

window.mainloop()
