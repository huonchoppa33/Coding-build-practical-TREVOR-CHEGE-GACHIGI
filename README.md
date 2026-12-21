# College Task Reminder Application

## Project overview

A beginner-friendly Python desktop application for college students. It uses a simple graphical interface to add, view, delete and complete tasks. Each task can include a due date, due time and location. The program checks due times and displays an on-screen reminder alert.

Tasks are kept in a Python list while the application is open. They are not saved permanently after the application is closed.

## Original AI prompt

> Build a simple python based task reminder application for college students. Include an icon where the user can add , delete or create a task , set the specified time of the task to be done , add an alert, location of where the task should take place .include an animation when a task has already been done or is to be done.make it beginner friendly

## AI tool used

- **AI coding assistant:** ChatGPT by OpenAI
- **Model used:** GPT-6
- **How it was used:** ChatGPT helped generate and explain a beginner-friendly Python solution. I reviewed the code and checked that it uses a list and loops rather than accepting generated code without review.

## Requirements

- Python 3
- Tkinter (included with most standard Python installations)
- No third-party packages are required.

## How to run

1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python task_reminder.py
```

A desktop window should open. Enter a task name, date in `YYYY-MM-DD` format, time in 24-hour `HH:MM` format, and an optional location. Click **Add Task**. Select a task to mark it done or delete it.

Keep the application open for due-time reminder alerts to appear.

## Main code explanation: list and loops

The application uses a list called `self.tasks` to store all tasks:

```python
self.tasks = []
```

Each task is stored as a dictionary containing its title, due date/time, location, completion status and alert status. When a new task is added, `self.tasks.append(task)` places it in the list.

The program uses loops in important places:

- `for number, task in enumerate(self.tasks, start=1)` goes through the list and displays every task in the numbered task list.
- `for task in self.tasks` checks each task to see whether its reminder time has arrived.

This confirms that the program uses **both a list and loops**, as required by the practical. The separate `add_task`, `delete_task` and `mark_task_done` functions make the main operations easier to understand and test.

## Test cases

The following are practical manual test cases for the graphical application. Run them on a computer with Python and Tkinter to confirm the visible results.

### Test case 1 — Add and display at least three tasks

**Steps / input:**

1. Open the program.
2. Add: `Attend lecture`, date today, a time later than the current time, location `Lecture Room 2`.
3. Add: `Complete assignment`, date today, a later time, location `Library`.
4. Add: `Study biology`, date today, a later time, location `Home`.

**Expected result:** All three tasks appear in the task list with their date, time and location. Each task is numbered and initially shows `○ TO DO`.

**Observed result to record after running:** __________________________________

### Test case 2 — Complete and delete tasks

**Steps / input:**

1. Select `Attend lecture` in the list and click **Mark as Done**.
2. Select `Complete assignment` and click **Delete Selected**.

**Expected result:** The completed task changes to `✓ DONE` and a green completion message appears briefly. The deleted task disappears from the list.

**Observed result to record after running:** __________________________________

### Additional reminder check

Add a task with today's date and a time about one minute in the future. Leave the application open. At or after the due time, an on-screen reminder should show the task name and location. The application checks reminders every 15 seconds.

## Improvement / correction I made

During my review, I improved the first simple console version into a Tkinter desktop application. I added separate functions for adding, deleting and completing tasks, plus validation for blank task names and incorrectly formatted dates or times. I also added a reminder check and a completion animation/message.

One important correction was to validate the date and time before saving a task. This prevents incorrectly formatted date/time values from being accepted and causing reminder-checking errors.

## Limitations

- Tasks are stored in memory only. Closing the application clears the task list.
- Alerts are on-screen pop-up messages, not phone notifications or sound alarms.
- The completion animation is a brief colour-changing status message, not a complex moving animation.
- The app must remain open to check due times and show alerts.
- The program is a desktop Tkinter application, not a mobile app.

## Conclusion

The program demonstrates Python lists, loops, functions, input validation and a simple graphical user interface. It supports adding, deleting and completing tasks, recording a due date/time and location, and displaying reminder alerts. Run the test cases above and write the actual observed results before submitting the practical.
