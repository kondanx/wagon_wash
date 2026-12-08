"""
Application entry point.
Connects the user interface (or CLI), business logic, and database modules.
"""

# Imports
import logic
import database
from time import sleep

# CREATE DATABASE MODULES
database.initialize_db()

logic.mode_changing()
# Variables
wait_for_button_enter = None



"""
wagons = input("Enter wagons' numbers: ").split()
print(wagons)
"""

"""
for wagon in wagons:
    start_time = logic.start_timer()

    print(f"When the wagon({wagon}) washed is finished, press the Enter key: ", end="")

    logic.wait_for_button()

    duration = logic.stop_timer(start_time)
    wagon_speed = logic.calculate_speed(duration)
    
    if (wagon_speed % 10 == 0):
        print(f"Wagon({wagon}) speed: {wagon_speed:g} km/h")
    else:
        print(f"Wagon({wagon}) speed: {wagon_speed} km/h")
"""