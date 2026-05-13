# To-Do List Application
 
# This program allows users to:
# 1. Add tasks
# 2. View tasks
# 3. Delete tasks
# 4. Quit the application
# Tasks are stored in a Python list.
# The program includes input validation
# and error handling using try, except,
# else, and finally blocks.
 


# List to store tasks
tasks = []


def display_menu():
    """
    Display the main menu options.
    """
    print("\n===== TO-DO LIST MENU =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Quit")


def add_task():
    """
    Add a task to the task list.
    """
    try:
        task = input("Enter a new task: ").strip()

        if not task:
            raise ValueError("Task cannot be empty.")

    except ValueError as error:
        print(f"Error: {error}")

    else:
        tasks.append(task)
        print(f'Task "{task}" added successfully!')

    finally:
        print("Add task operation completed.")


def view_tasks():
    """
    Display all tasks in the task list.
    """
    try:
        if len(tasks) == 0:
            raise IndexError("There are no tasks to view.")

    except IndexError as error:
        print(f"Error: {error}")

    else:
        print("\n===== YOUR TASKS =====")

        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

    finally:
        print("View tasks operation completed.")


def delete_task():
    """
    Delete a task from the task list.
    """
    try:
        if len(tasks) == 0:
            raise IndexError("There are no tasks to delete.")

        view_tasks()

        task_number = int(input("Enter the task number to delete: "))

        if task_number < 1 or task_number > len(tasks):
            raise ValueError("Task number does not exist.")

    except ValueError as error:
        print(f"Error: {error}")

    except IndexError as error:
        print(f"Error: {error}")

    else:
        removed_task = tasks.pop(task_number - 1)
        print(f'Task "{removed_task}" deleted successfully!')

    finally:
        print("Delete task operation completed.")


def main():
    """
    Main program loop.
    """
    print("Welcome to the To-Do List Application!")

    while True:
        display_menu()

        try:
            choice = input("Choose an option (1-4): ")

            if choice not in ["1", "2", "3", "4"]:
                raise ValueError("Invalid menu option selected.")

        except ValueError as error:
            print(f"Error: {error}")

        else:
            if choice == "1":
                add_task()

            elif choice == "2":
                view_tasks()

            elif choice == "3":
                delete_task()

            elif choice == "4":
                print("Thank you for using the To-Do List Application!")
                break

        finally:
            print("Returning to main menu...")


# Run the program
main()