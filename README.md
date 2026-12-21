# Task Reminder Application

## Project overview

A beginner-friendly Python task reminder program for college students. It asks the user to enter at least three tasks, stores them in a Python list, and displays them in a numbered list.

## Original AI prompt

> Build a simple python based task reminder application for college students. Include an icon where the user can add , delete or create a task , set the specified time of the task to be done , add an alert, location of where the task should take place .include an animation when a task has already been done or is to be done.make it beginner friendly

## AI coding tool used

- **Tool:** ChatGPT (OpenAI)
- **Model:** GPT-6
- **How it was used:** To generate a beginner-friendly Python starting point, explain the code, and help review and test the program. The generated code was reviewed rather than accepted blindly.

## How to run the program

1. Make sure Python 3 is installed.
2. Open a terminal in the folder containing `task_reminder.py`.
3. Run:

```bash
python task_reminder.py
```

4. Enter a number of tasks (at least 3), then type each task when prompted.

## Main code explanation

The program uses a Python list named `tasks` to store the task descriptions entered by the user.

- `tasks = []` creates an empty list.
- The `for` loop asks the user for each task.
- `tasks.append(task)` adds each valid task to the list.
- `enumerate(tasks, start=1)` loops through the stored tasks and gives each one a number starting from 1.
- The final `print` statements display the numbered task list.

This demonstrates the use of a **list**, **loops**, user input, and output.

## Test cases and observed results

The program was run with the following two sets of inputs. Both runs completed successfully (exit code 0).

### Test case 1 — Three valid tasks

**Input:**

```text
3
Attend lecture
Complete assignment
Study biology
```

**Observed result:**

```text
=== YOUR TASKS ===
1. Attend lecture
2. Complete assignment
3. Study biology

You have successfully saved your tasks for this session.
```

**Result:** Pass. The program accepted three tasks, stored them, and displayed them in the correct numbered order.

### Test case 2 — Too few tasks, then valid input

**Input:**

```text
2
3
Library research
Group meeting
Submit report
```

**Observed result:**

The program displayed:

```text
Please enter at least 3 tasks.
```

It then asked for the number again. After the user entered 3 and supplied the task names, it displayed:

```text
=== YOUR TASKS ===
1. Library research
2. Group meeting
3. Submit report

You have successfully saved your tasks for this session.
```

**Result:** Pass. The program rejected a number below three, allowed the user to try again, and then displayed the three tasks correctly.

## Improvement / correction made

Input validation was included to make the program more reliable for beginners:

1. It checks that the user enters at least three tasks. If the number is too small, it displays an error message and asks again.
2. It catches non-numeric input using `try/except ValueError`, instead of allowing the program to crash.
3. It uses `.strip()` and checks for an empty task, so a blank entry is not added to the list.

The minimum-task validation was verified in Test case 2. The program also handles invalid numbers and blank task entries by asking the user to try again.

## Scope and current limitations

The original prompt describes a graphical interface with icons, task deletion, scheduled times, alerts, locations, and animations. The current `task_reminder.py` is a **console-based practical version** focused on the examination's stated core requirements: entering at least three tasks, storing them in a list, and displaying them in a numbered list.

The current version does **not** yet provide a graphical interface, delete or edit controls, scheduled notifications, location fields, animations, or permanent file/database storage. These would be future improvements; they should not be considered completed features.

## Conclusion

The program meets the core Task 4 practical requirements. It uses a list and loops, accepts at least three tasks, displays them in numbered order, and has been tested with two different input sets. The code is kept simple so a beginner can read and explain it.
