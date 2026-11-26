"""
Application entry point.
Connects the user interface (or CLI), business logic, and database modules.
"""

# Imports
import logic
import database
from time import sleep

# Variables
wait_for_button_enter = None

wagons = input("Enter wagons' numbers: ").split()
print(wagons)

for wagon in wagons:
    start_time = logic.start_timer()
    sleep(1)
    duration = round(logic.stop_timer(start_time))
    wagon_speed = logic.calculate_speed(duration)
    print(wagon_speed)