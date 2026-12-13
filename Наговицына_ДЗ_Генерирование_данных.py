'''15.1'''
import matplotlib.pyplot as plt

x_values = list(range(1, 6))
y_values = [x**3 for x in x_values]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=100)

ax.set_title("Кубы", fontsize=24)
ax.set_xlabel("Значение", fontsize=14)
ax.set_ylabel("Куб значения", fontsize=14)

ax.axis([0, 6, 0, 150])

plt.show()

x_values = list(range(1, 5001))
y_values = [x**3 for x in x_values]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, s=10)

ax.set_title("Кубы", fontsize=24)
ax.set_xlabel("Значение", fontsize=14)
ax.set_ylabel("Куб значения", fontsize=14)

ax.axis([0, 5100, 0, 130000000000])
plt.show()


'''15.2'''
x_values = list(range(1, 5001))
y_values = [x**3 for x in x_values]

fig, ax = plt.subplots()
ax.scatter(x_values, y_values, c='red', s=10)

ax.set_title("Цветные кубы", fontsize=24)
ax.set_xlabel("Значение", fontsize=14)
ax.set_ylabel("Куб значения", fontsize=14)
ax.tick_params(axis='both', labelsize=14)

ax.axis([0, 5000, 0, 125_000_000_000])

plt.show()

'''15.3'''

from random_walk import RandomWalk

# Построение случайного блуждания.
rw = RandomWalk()        
rw.fill_walk()

# Нанесение точек на диаграмму.
plt.style.use('classic')
fig, ax = plt.subplots()
ax.plot(rw.x_values, rw.y_values, linewidth=1)  

plt.show()