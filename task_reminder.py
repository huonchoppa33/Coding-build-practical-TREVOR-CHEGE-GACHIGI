# Task Reminder Application
# This program lets a user enter at least three tasks and displays them
# in a numbered list.

def main():
    print("=== TASK REMINDER ===")

    # Ask how many tasks the user wants to enter.
    while True:
        try:
            number_of_tasks = int(input("How many tasks would you like to add? (minimum 3): "))

            if number_of_tasks >= 3:
                break

            print("Please enter at least 3 tasks.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Store each task in a list.
    tasks = []

    for task_number in range(1, number_of_tasks + 1):
        while True:
            task = input(f"Enter task {task_number}: ").strip()

            if task:
                tasks.append(task)
                break

            print("A task cannot be empty. Please try again.")

    # Display all tasks in a numbered list.
    print("\n=== YOUR TASKS ===")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    print("\nYou have successfully saved your tasks for this session.")


if __name__ == "__main__":
    main()
