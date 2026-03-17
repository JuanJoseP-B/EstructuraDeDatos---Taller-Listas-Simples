import tkinter as tk
from tkinter import messagebox

# Node class for singly linked list
class TaskNode:
    def __init__(self, task):
        self.task = task
        self.next = None

# Linked List class
class TaskList:
    def __init__(self):
        self.head = None

    def add_task(self, task):
        new_node = TaskNode(task)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node

    def get_tasks(self):
        tasks = []
        current = self.head
        while current is not None:
            tasks.append(current.task)
            current = current.next
        return tasks

# GUI Application
class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Task Manager - Linked List")
        self.root.geometry("400x400")

        self.task_list = TaskList()

        self.title_label = tk.Label(root, text="Task Manager", font=("Arial", 16))
        self.title_label.pack(pady=10)

        self.entry = tk.Entry(root, width=30)
        self.entry.pack(pady=5)

        self.add_button = tk.Button(root, text="Add Task", command=self.add_task)
        self.add_button.pack(pady=5)

        self.show_button = tk.Button(root, text="Show Tasks", command=self.show_tasks)
        self.show_button.pack(pady=5)

        self.listbox = tk.Listbox(root, width=40, height=10)
        self.listbox.pack(pady=10)

    def add_task(self):
        task_text = self.entry.get()
        if task_text == "":
            messagebox.showwarning("Warning", "Please enter a task")
            return
        self.task_list.add_task(task_text)
        self.entry.delete(0, tk.END)
        messagebox.showinfo("Success", "Task added successfully")

    def show_tasks(self):
        self.listbox.delete(0, tk.END)
        tasks = self.task_list.get_tasks()
        for task in tasks:
            self.listbox.insert(tk.END, task)

# Main execution
if __name__ == "__main__":
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()