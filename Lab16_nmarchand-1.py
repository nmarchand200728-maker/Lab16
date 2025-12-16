"""
Program Name: Lab16_nmarchand_1
Author: Nathaniel Marchand
Purpose: Read unemployment data from OHRU.csv and plot it.
Date: 12/15/25
"""

import csv
import matplotlib
import matplotlib.pyplot as plt
from datetime import datetime

#Lists to store information.
dates = []
unemployment = []

with open("OHUR.csv", "r") as file:
    reader = csv.reader(file)

    header = next(reader)
    #Analyzing header with enumerate.
    print("Header Informtation:")
    for index, column in enumerate(header):
        print(f"Column {index}: {column}")
    #Reading Data.
    for row in reader:

        date = datetime.strptime(row[0], "%Y-%m-%d")
        rate = float(row[1])

        dates.append(date)
        unemployment.append(rate)
#Plotting Data.
plt.figure()
plt.plot(dates, unemployment)

#Labels.
plt.xlabel("Date")
plt.ylabel("Unemployment Rate (%)")
plt.title("Ohio Unemployment Rate (1976-Present)")

#Display Plot.
plt.show()