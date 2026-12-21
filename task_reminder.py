"""
Task Reminder Application for College Students
Run with: python task_reminder.py

This beginner-friendly Tkinter application stores tasks in a Python list.
It supports adding, deleting and completing tasks, due dates and times,
locations, and on-screen reminder alerts.
"""

import tkinter as tk
from tkinter import messagebox
from datetime import datetime


def add_task(tasks, title, due_date, due_time, location):
    """Validate and add one task to the tasks list."""
    title = title.strip()
    location = location.strip()

    if not title:
        raise ValueError("Please enter a task name.")

    try:
        due = datetime.strptime(
            due_date.strip() + " " + due_time.strip(),
            "%Y-%m-%d %H:%M"
        )
    except ValueError:
        raise ValueError("Enter the date as YYYY-MM-DD and time as HH:MM.")

    task = {
        "title": title,
        "due": due,
        "location": location if location else "Not specified",
        "done": False,
        "alerted": False
    }
    tasks.append(task)
    return task


def delete_task(tasks, index):
    """Remove a task using its position in the list."""
    if index < 0 or index >= len(tasks):
        raise IndexError("Select a valid task first.")
    return tasks.pop(index)


def mark_task_done(tasks, index):
    """Mark a selected task as completed."""
    if index < 0 or index >= len(tasks):
        raise IndexError("Select a valid task first.")
    tasks[index]["done"] = True


class TaskReminderApp:
    def __init__(self, root):
        self.root = root
        self.root.title("College Task Reminder")
        self.root.geometry("760x570")
        self.root.minsize(620, 500)
        self.root.configure(bg="#f2f5f9")

        # All tasks are stored in this list while the program is running.
        self.tasks = []

        self.build_window()
        self.refresh_tasks()
        self.check_reminders()

    def build_window(self):
        heading = tk.Label(
            self.root,
            text="📚 College Task Reminder",
            font=("Arial", 22, "bold"),
            bg="#f2f5f9",
            fg="#17365d"
        )
        heading.pack(pady=(16, 4))

        subtitle = tk.Label(
            self.root,
            text="Plan your study sessions, deadlines and college activities.",
            font=("Arial", 10),
            bg="#f2f5f9",
            fg="#526174"
        )
        subtitle.pack(pady=(0, 12))

        form = tk.Frame(self.root, bg="white", padx=14, pady=12)
        form.pack(fill="x", padx=18)

        tk.Label(form, text="Task name:", bg="white").grid(
            row=0, column=0, sticky="w", padx=5, pady=5
        )
        self.title_entry = tk.Entry(form, width=34)
        self.title_entry.grid(row=0, column=1, sticky="ew", padx=5, pady=5)

        tk.Label(form, text="Date (YYYY-MM-DD):", bg="white").grid(
            row=1, column=0, sticky="w", padx=5, pady=5
        )
        self.date_entry = tk.Entry(form, width=34)
        self.date_entry.grid(row=1, column=1, sticky="ew", padx=5, pady=5)
        self.date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))

        tk.Label(form, text="Time (HH:MM, 24-hour):", bg="white").grid(
            row=2, column=0, sticky="w", padx=5, pady=5
        )
        self.time_entry = tk.Entry(form, width=34)
        self.time_entry.grid(row=2, column=1, sticky="ew", padx=5, pady=5)

        tk.Label(form, text="Location:", bg="white").grid(
            row=3, column=0, sticky="w", padx=5, pady=5
        )
        self.location_entry = tk.Entry(form, width=34)
        self.location_entry.grid(row=3, column=1, sticky="ew", padx=5, pady=5)

        form.grid_columnconfigure(1, weight=1)

        add_button = tk.Button(
            form, text="➕ Add Task", command=self.add_task,
            bg="#1769aa", fg="white", activebackground="#12558a",
            relief="flat", padx=12, pady=6
        )
        add_button.grid(row=4, column=0, columnspan=2, pady=(10, 2))

        tk.Label(
            self.root, text="Your task list",
            font=("Arial", 14, "bold"), bg="#f2f5f9", fg="#17365d"
        ).pack(anchor="w", padx=22, pady=(14, 5))

        list_frame = tk.Frame(self.root, bg="#f2f5f9")
        list_frame.pack(fill="both", expand=True, padx=18, pady=(0, 8))

        self.task_list = tk.Listbox(
            list_frame, font=("Arial", 10), height=9,
            selectmode=tk.SINGLE, activestyle="dotbox"
        )
        self.task_list.pack(side="left", fill="both", expand=True)

        scrollbar = tk.Scrollbar(list_frame, command=self.task_list.yview)
        scrollbar.pack(side="right", fill="y")
        self.task_list.config(yscrollcommand=scrollbar.set)

        buttons = tk.Frame(self.root, bg="#f2f5f9")
        buttons.pack(pady=5)

        tk.Button(
            buttons, text="✓ Mark as Done", command=self.complete_task,
            bg="#218838", fg="white", relief="flat", padx=10, pady=6
        ).pack(side="left", padx=5)

        tk.Button(
            buttons, text="🗑 Delete Selected", command=self.remove_task,
            bg="#bd3545", fg="white", relief="flat", padx=10, pady=6
        ).pack(side="left", padx=5)

        self.status_label = tk.Label(
            self.root, text="Add at least three tasks for your practical test.",
            bg="#f2f5f9", fg="#526174", font=("Arial", 9)
        )
        self.status_label.pack(pady=(4, 12))

    def add_task(self):
        try:
            add_task(
                self.tasks,
                self.title_entry.get(),
                self.date_entry.get(),
                self.time_entry.get(),
                self.location_entry.get()
            )
        except ValueError as error:
            messagebox.showerror("Invalid task", str(error))
            return

        self.title_entry.delete(0, tk.END)
        self.location_entry.delete(0, tk.END)
        self.refresh_tasks()
        self.status_label.config(text="Task added successfully.")

    def selected_index(self):
        selected = self.task_list.curselection()
        if not selected:
            messagebox.showwarning("No task selected", "Please select a task first.")
            return None
        return selected[0]

    def remove_task(self):
        index = self.selected_index()
        if index is None:
            return

        delete_task(self.tasks, index)
        self.refresh_tasks()
        self.status_label.config(text="Selected task deleted.")

    def complete_task(self):
        index = self.selected_index()
        if index is None:
            return

        mark_task_done(self.tasks, index)
        self.refresh_tasks()
        self.animate_completion("✓ Task completed! Well done!")

    def animate_completion(self, message):
        # A simple colour-changing message gives visual feedback.
        self.status_label.config(text=message, fg="#16833b")
        self.root.after(
            900,
            lambda: self.status_label.config(
                text="Keep going — you are making progress!",
                fg="#526174"
            )
        )

    def refresh_tasks(self):
        self.task_list.delete(0, tk.END)

        # This loop displays every task stored in the list.
        for number, task in enumerate(self.tasks, start=1):
            state = "✓ DONE" if task["done"] else "○ TO DO"
            line = (
                f"{number}. {state} | {task['title']} | "
                f"{task['due'].strftime('%Y-%m-%d %H:%M')} | "
                f"Location: {task['location']}"
            )
            self.task_list.insert(tk.END, line)

        self.status_label.config(
            text=f"{len(self.tasks)} task(s) in your list.",
            fg="#526174"
        )

    def check_reminders(self):
        now = datetime.now()

        # This loop checks each unfinished task for its reminder time.
        for task in self.tasks:
            if not task["done"] and not task["alerted"] and now >= task["due"]:
                task["alerted"] = True
                messagebox.showinfo(
                    "Task reminder",
                    f"It is time for: {task['title']}\n"
                    f"Location: {task['location']}"
                )

        # Check again after 15 seconds while the window remains open.
        self.root.after(15000, self.check_reminders)


def main():
    window = tk.Tk()
    TaskReminderApp(window)
    window.mainloop()


if __name__ == "__main__":
    main()
