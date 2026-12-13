import csv
from datetime import datetime
from matplotlib import pyplot as plt

filename = 'sitka_weather_07-2018_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    dates, precipitations = [], []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        precipitation = float(row[3])
        dates.append(current_date)
        precipitations.append(precipitation)

plt.style.use('classic')
fig, ax = plt.subplots()
ax.plot(dates, precipitations, c='blue')
plt.title("Ежедневные осадки, Июль 2018", fontsize=24)
plt.xlabel('', fontsize=16)
fig.autofmt_xdate()
plt.ylabel("Осадки (дюймы)", fontsize=16)
plt.tick_params(axis='both', which='major', labelsize=16)

plt.show()