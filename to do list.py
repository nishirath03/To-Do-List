import tkinter as tk
from tkinter import messagebox

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📝 To-Do List App")
        self.root.geometry("400x500")
        self.root.config(bg="#f0f8ff")

        self.tasks = []

        tk.Label(root, text="My To-Do List", font=("Arial", 18, "bold"), bg="#4682b4", fg="white").pack(fill=tk.X)

        self.task_entry = tk.Entry(root, font=("Arial", 14), width=25, bd=3)
        self.task_entry.pack(pady=15)

        frame = tk.Frame(root, bg="#f0f8ff")
        frame.pack()

        tk.Button(frame, text="Add Task", font=("Arial", 12), bg="#4682b4", fg="white",
                  command=self.add_task).grid(row=0, column=0, padx=5)
        tk.Button(frame, text="Delete Task", font=("Arial", 12), bg="#ff6b6b", fg="white",
                  command=self.delete_task).grid(row=0, column=1, padx=5)
        tk.Button(frame, text="Clear All", font=("Arial", 12), bg="#6a5acd", fg="white",
                  command=self.clear_tasks).grid(row=0, column=2, padx=5)

        self.listbox = tk.Listbox(root, font=("Arial", 14), width=35, height=15, bd=4, selectbackground="#87cefa")
        self.listbox.pack(pady=15)

        self.load_tasks()

        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def add_task(self):
        task = self.task_entry.get().strip()
        if task:
            self.listbox.insert(tk.END, task)
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("⚠️ Empty Task", "Please enter a task before adding!")

    def delete_task(self):
        try:
            selected = self.listbox.curselection()[0]
            self.listbox.delete(selected)
        except IndexError:
            messagebox.showwarning("⚠️ No Selection", "Please select a task to delete!")

    def clear_tasks(self):
        if messagebox.askyesno("Confirm", "Are you sure you want to clear all tasks?"):
            self.listbox.delete(0, tk.END)

    def load_tasks(self):
        try:
            with open("tasks.txt", "r") as file:
                tasks = file.readlines()
                for task in tasks:
                    self.listbox.insert(tk.END, task.strip())
        except FileNotFoundError:
            pass

    def save_tasks(self):
        tasks = self.listbox.get(0, tk.END)
        with open("tasks.txt", "w") as file:
            for task in tasks:
                file.write(task + "\n")

    def on_close(self):
        self.save_tasks()
        self.root.destroy()
if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
