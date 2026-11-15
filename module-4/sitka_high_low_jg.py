# Name: Jonathan Guadron
# Date: November 15, 2026
# Assignment 4.2: Brownfield + Flowchart(s)
# Purpose: Let the user view high or low temperatures until they choose to exit.
# Reference: Instructor-provided sitka_highs.py and CSV in sitka_weather.zip.
# Python CSV documentation: https://docs.python.org/3/library/csv.html
# Matplotlib quick start: https://matplotlib.org/stable/users/explain/quick_start.html

import csv
import sys
from datetime import datetime

from matplotlib import pyplot as plt

filename = 'sitka_weather_2018_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)

    # Get the dates, highs, and lows from the file.
    dates, highs, lows = [], [], []
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        dates.append(current_date)
        high = int(row[5])
        highs.append(high)
        low = int(row[6])
        lows.append(low)

# Explain how to use the menu and return after viewing a graph.
print('Sitka Weather - 2018')
print('Type Highs to see the high temperatures in red.')
print('Type Lows to see the low temperatures in blue.')
print('Close the graph window to return to the menu.')
print('Type Exit to stop the program.')

# Keep showing the menu until the user chooses Exit.
while True:
    print('\nMenu: Highs, Lows, or Exit')
    choice = input('Enter your choice: ').upper()

    # Choose the temperatures, color, and title for the graph.
    if choice == 'HIGHS':
        temperatures = highs
        color = 'red'
        title = 'Daily high temperatures - 2018'
    elif choice == 'LOWS':
        temperatures = lows
        color = 'blue'
        title = 'Daily low temperatures - 2018'
    elif choice == 'EXIT':
        print('Thanks for using the Sitka Weather program. Goodbye!')
        sys.exit()
    else:
        print('Please enter Highs, Lows, or Exit.')
        continue

    # Plot the high or low temperatures the user selected.
    fig, ax = plt.subplots()
    ax.plot(dates, temperatures, c=color)

    # Format the graph using the same settings as the starter.
    plt.title(title, fontsize=24)
    plt.xlabel('', fontsize=16)
    fig.autofmt_xdate()
    plt.ylabel('Temperature (F)', fontsize=16)
    plt.tick_params(axis='both', which='major', labelsize=16)

    # Show the graph, then return to the menu when it closes.
    plt.show()
    plt.close(fig)
