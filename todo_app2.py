import tkinter as tk
root = tk.Tk()
root.title("To-Do App")

def add_task():
    task = entry.get()
    listbox.insert(tk.END, task)
    entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()
    if selected:
        listbox.delete(selected)

def mark_complete():
    selected = listbox.curselection()
    if selected:
        task = listbox.get(selected)
        listbox.delete(selected)
        listbox.insert(selected, "✔ " + task)

def clear_all():
    listbox.delete(0, tk.END)

entry = tk.Entry(root)
entry.pack()

tk.button = tk.Button(root, text="Add", command=add_task).pack()
tk.Button(root, text="Delete", command=delete_task).pack()
tk.Button(root, text="Mark Complete", command=mark_complete).pack()
tk.Button(root, text="Clear All", command=clear_all).pack()

listbox = tk.Listbox(root)
listbox.pack()

root.mainloop()