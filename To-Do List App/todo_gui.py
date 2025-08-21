# todo_gui.py

import tkinter as tk
from tkinter import messagebox

FILENAME = "todo_list.txt"

# Load tasks from file
def load_tasks():
    try:
        with open(FILENAME, "r") as file:
            return [line.strip() for line in file]
    except FileNotFoundError:
        return []

# Save tasks to file
def save_tasks():
    with open(FILENAME, "w") as file:
        for task in task_listbox.get(0, tk.END):
            file.write(task + "\n")

# Add a new task
def add_task():
    task = task_entry.get()
    if task:
        task_listbox.insert(tk.END, task)
        task_entry.delete(0, tk.END)
        save_tasks()
    else:
        messagebox.showwarning("Input Error", "Please enter a task.")

# Delete selected task
def delete_task():
    selected = task_listbox.curselection()
    if selected:
        task_listbox.delete(selected)
        save_tasks()
    else:
        messagebox.showwarning("Selection Error", "Please select a task to delete.")

# GUI setup
root = tk.Tk()
root.title("📝 To-Do List App")
root.geometry("400x400")

# Entry field
task_entry = tk.Entry(root, font=("Arial", 14))
task_entry.pack(pady=10)

# Add button
add_button = tk.Button(root, text="Add Task", font=("Arial", 12), command=add_task)
add_button.pack(pady=5)

# Task list
task_listbox = tk.Listbox(root, font=("Arial", 12), width=35, height=10)
task_listbox.pack(pady=10)

# Delete button
delete_button = tk.Button(root, text="Delete Task", font=("Arial", 12), command=delete_task)
delete_button.pack(pady=5)

# Load existing tasks into the listbox
for task in load_tasks():
    task_listbox.insert(tk.END, task)

# Run the app
root.mainloop()
