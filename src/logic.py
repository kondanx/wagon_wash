"""
Core business logic.
Handles wash duration timing, wagon speed calculation, and queue management.
"""

# Imports
import database
from time import perf_counter, sleep


### FUNCTIONS

def start_timer():
    """Records the current start time."""
    start_time = perf_counter()
    return start_time


def stop_timer(start_time):
    """Records the current end time."""
    end_time = perf_counter()
    duration = end_time - start_time
    return duration


def calculate_speed(duration):
    """Calculates the speed of the wagon duration."""
    # Variables
    wagon_length = 25 # In meters
    wagon_speed = (wagon_length / duration) * 3.6 # In km/h

    wagon_speed = round(wagon_speed, 1)

    return wagon_speed

def wait_for_button():
    """Waiting for a key press."""
    waiting_zero = input()
    while(waiting_zero == " "):
        sleep(1)

def mode_changing():
    """Changes the operating mode in console."""
    mode = int(input(f"Choose the mode you need" \
                "\n=========================" \
                "\n1.Log in to account." \
                "\n2.Add new account." \
                "\n=========================" \
                "\nEnter the mode you need(1/2): "))
    if (mode == 1):
        login = input("Enter your login: ")
        password = database.return_user_password(login)
        user_password = input("Enter your password: ")
        stored_hash = database.return_user_password(login)
        if database.check_password(stored_hash, user_password):    
            first_name = database.return_user_first_name(login)
            last_name = database.return_user_last_name(login)
            print("Your password is correct!")
            print(f"Hello, {first_name} {last_name}!")
        else:
            print("Your password isn't correct!")

    elif (mode == 2):
        login = input("Enter your login: ")
        first_name = input("Enter your first name: ")
        last_name = input("Enter your last name: ")
        password = input("Enter your password: ")
        database.create_user(login, first_name, last_name, password)
        print("Account created succesfully!")