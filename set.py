# To-Do List App

all_tasks = []

# Function to add a task
def add_task(task, list):
    list.append(task)
    print(f"Task '{task}' added to the list.")
    return list

# Function to delete a task
def delete_task(task_num, list):
    try:
        task_num = int(task_num)  # Ensure the task number is an integer
        if 1 <= task_num <= len(list):  # Check if the task number is valid
            removed_task = list.pop(task_num - 1)
            print(f"Task '{removed_task}' deleted.")
        else:
            print("Invalid task number. Please try again.")
    except ValueError:
        print("Invalid input. Please enter a valid task number.")

# Function to view all tasks
def view_all_tasks():
    if not all_tasks:
        print("No tasks found!")
    else:
        print("Here are your tasks:")
        for idx, task in enumerate(all_tasks, 1):
            print(f"{idx}. {task}")

# Function to exit the app
def exit_app():
    print("Exiting the application. Goodbye!")
    exit()  # Ends the program

# Main function for the app
def main():
    print('====================================================')
    print('|                     TO-DO LIST APP               |')
    print('====================================================')
    print('1. Add a Task')
    print('2. Delete a Task')
    print('3. View All Tasks')
    print('4. Exit the App')
    print('====================================================')

# Main loop for the app
while True:
    try:
        main()
        choice = input('Enter your choice: ')
        
        if choice == "":
            print('Your Input is Empty.')
        elif choice == "1":
            new_task = input('Enter the task: ')
            add_task(new_task, all_tasks)
        elif choice == "2":
            if len(all_tasks) == 0:
                print("No tasks to delete.")
            else:
                view_all_tasks()
                task_num = input("Enter the task number to delete: ")
                delete_task(task_num, all_tasks)
        elif choice == "3":
            view_all_tasks()
        elif choice == "4":
            exit_app()  # Exit the program
        else:
            print('Invalid choice, please select a valid option.')
    except ValueError:
        print('====================================================')
        print('|                Input is Invalid                  |')
        print('====================================================')
