
import random

# Welcome message
print("====================================")
print("       WELCOME TO MY MINI-TOOLKIT")
print("====================================")


# Tool 1: Simple Calculator
def calculator():
    print("\n--- SIMPLE CALCULATOR ---")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\n1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")

    operation = input("Choose an operation: ")

    if operation == "1":
        result = num1 + num2
        print(f"Result: {result}")

    elif operation == "2":
        result = num1 - num2
        print(f"Result: {result}")

    elif operation == "3":
        result = num1 * num2
        print(f"Result: {result}")

    elif operation == "4":
        if num2 != 0:
            result = num1 / num2
            print(f"Result: {result}")
        else:
            print("Sorry! Division by zero is not allowed.")

    else:
        print("Invalid operation!")


# Tool 2: Number Guessing Game
def guessing_game():
    print("\n--- NUMBER GUESSING GAME ---")

    secret_number = random.randint(1, 10)
    guess = 0

    while guess != secret_number:
        guess = int(input("Guess a number between 1 and 10: "))

        if guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print(f"Congratulations! You guessed {secret_number}!")


# Tool 3: To-Do List
def todo_list():
    tasks = []

    while True:
        print("\n--- TO-DO LIST ---")
        print("1. Add a task")
        print("2. View tasks")
        print("3. Remove a task")
        print("4. Return to main menu")

        choice = input("Choose an option: ")

        if choice == "1":
            task = input("Enter your task: ")
            tasks.append(task)
            print(f"Task '{task}' added successfully!")

        elif choice == "2":
            if len(tasks) == 0:
                print("Your task list is empty.")
            else:
                print("\nYour tasks:")
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

        elif choice == "3":
            if len(tasks) == 0:
                print("There are no tasks to remove.")
            else:
                for number, task in enumerate(tasks, start=1):
                    print(f"{number}. {task}")

                try:
                    task_number = int(input("Enter task number to remove: "))

                    if 1 <= task_number <= len(tasks):
                        removed_task = tasks.pop(task_number - 1)
                        print(f"Removed: {removed_task}")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Please enter a valid number.")

        elif choice == "4":
            print("Returning to the main menu...")
            break

        else:
            print("Invalid choice! Please try again.")


# Tool 4: Name Formatter
def name_formatter():
    print("\n--- NAME FORMATTER ---")

    first_name = input("Enter your first name: ")
    last_name = input("Enter your last name: ")

    full_name = first_name.strip().title() + " " + last_name.strip().title()

    print(f"Your formatted name is: {full_name}")


# Main menu loop
while True:
    print("\n====================================")
    print("       PERSONAL MINI-TOOLKIT")
    print("====================================")
    print("1. Simple Calculator")
    print("2. Number Guessing Game")
    print("3. To-Do List")
    print("4. Name Formatter")
    print("5. Quit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        calculator()

    elif choice == "2":
        guessing_game()

    elif choice == "3":
        todo_list()

    elif choice == "4":
        name_formatter()

    elif choice == "5":
        print("\nThank you for using my Personal Mini-Toolkit!")
        print("Goodbye! Have a wonderful day.")
        break

    else:
        print("Sorry! Invalid choice. Please select a number between 1 and 5.")
