

tasks = []
status = []



def add_task(task_name):
    tasks.append(task_name)
    status.append("Pending")


def update_task(index, new_name):
    if 0 <= index < len(tasks):
        tasks[index] = new_name
        return True
    return False


def delete_task(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
        status.pop(index)
        return True
    return False


def complete_task(index):
    if 0 <= index < len(tasks):
        status[index] = "Completed"
        return True
    return False




def run_gui():
    import tkinter as tk
    from tkinter import messagebox, simpledialog

    root = tk.Tk()
    root.title("To-Do List")
    root.geometry("450x550")
    root.configure(bg="#1e1e2e")
    root.resizable(False, False)

    tk.Label(root, text="TO-DO LIST", font=("Segoe UI", 18, "bold"),
             bg="#1e1e2e", fg="#f5e0dc").pack(pady=12)

    listbox = tk.Listbox(root, width=45, height=15, font=("Segoe UI", 11),
                          bg="#313244", fg="#cdd6f4", selectbackground="#89b4fa",
                          activestyle="none", bd=0, highlightthickness=0)
    listbox.pack(pady=8, padx=15)

    entry_frame = tk.Frame(root, bg="#1e1e2e")
    entry_frame.pack(pady=6)

    entry = tk.Entry(entry_frame, width=28, font=("Segoe UI", 11))
    entry.grid(row=0, column=0, padx=5)

    def refresh_list():
        listbox.delete(0, tk.END)
        if not tasks:
            listbox.insert(tk.END, "  (no tasks yet)")
        else:
            for i, (t, s) in enumerate(zip(tasks, status)):
                mark = "\u2714" if s == "Completed" else "\u2022"
                listbox.insert(tk.END, f" {mark} {i + 1}. {t}   [{s}]")

    def get_selected_index():
        sel = listbox.curselection()
        if not sel or not tasks:
            messagebox.showwarning("No selection", "Select a task first.")
            return None
        return sel[0]

    def on_add():
        text = entry.get().strip()
        if not text:
            messagebox.showwarning("Empty task", "Type a task before adding.")
            return
        add_task(text)
        entry.delete(0, tk.END)
        refresh_list()

    def on_update():
        idx = get_selected_index()
        if idx is None:
            return
        new_text = simpledialog.askstring("Update Task", "Enter new task text:",
                                           initialvalue=tasks[idx])
        if new_text:
            update_task(idx, new_text.strip())
            refresh_list()

    def on_delete():
        idx = get_selected_index()
        if idx is None:
            return
        if messagebox.askyesno("Delete Task", f"Delete '{tasks[idx]}'?"):
            delete_task(idx)
            refresh_list()

    def on_complete():
        idx = get_selected_index()
        if idx is None:
            return
        complete_task(idx)
        refresh_list()

    tk.Button(entry_frame, text="Add", command=on_add, bg="#a6e3a1",
              fg="#1e1e2e", font=("Segoe UI", 10, "bold"), width=8, bd=0,
              cursor="hand2").grid(row=0, column=1)

    btn_frame = tk.Frame(root, bg="#1e1e2e")
    btn_frame.pack(pady=10)

    btn_style = dict(font=("Segoe UI", 10, "bold"), width=10, bd=0, cursor="hand2")

    tk.Button(btn_frame, text="Update", command=on_update, bg="#89b4fa",
              fg="white", **btn_style).grid(row=0, column=0, padx=4, pady=4)
    tk.Button(btn_frame, text="Complete", command=on_complete, bg="#f9e2af",
              fg="#1e1e2e", **btn_style).grid(row=0, column=1, padx=4, pady=4)
    tk.Button(btn_frame, text="Delete", command=on_delete, bg="#f38ba8",
              fg="white", **btn_style).grid(row=0, column=2, padx=4, pady=4)
    tk.Button(btn_frame, text="Exit", command=root.destroy, bg="#6c7086",
              fg="white", **btn_style).grid(row=1, column=1, pady=4)

    entry.bind("<Return>", lambda e: on_add())
    refresh_list()
    root.mainloop()




def print_header():
    print("=" * 34)
    print("         TO-DO LIST")
    print("=" * 34)
    print("(No display detected — running in console mode)")


def print_menu():
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Complete Task")
    print("6. Exit")


def print_tasks():
    if not tasks:
        print("No tasks.")
        return
    for i in range(len(tasks)):
        mark = "[x]" if status[i] == "Completed" else "[ ]"
        print(f"{i + 1}. {mark} {tasks[i]} - {status[i]}")


def run_console():
    print_header()
    while True:
        print_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            add_task(input("Enter task: "))
            print("Task added!")

        elif choice == "2":
            print_tasks()

        elif choice == "3":
            if not tasks:
                print("No tasks.")
                continue
            for i in range(len(tasks)):
                print(i + 1, tasks[i])
            number = int(input("Enter task number: "))
            if update_task(number - 1, input("Enter new task: ")):
                print("Task updated!")
            else:
                print("Invalid number.")

        elif choice == "4":
            if not tasks:
                print("No tasks.")
                continue
            for i in range(len(tasks)):
                print(i + 1, tasks[i])
            number = int(input("Enter task number: "))
            if delete_task(number - 1):
                print("Task deleted!")
            else:
                print("Invalid number.")

        elif choice == "5":
            if not tasks:
                print("No tasks.")
                continue
            print_tasks()
            number = int(input("Enter task number: "))
            if complete_task(number - 1):
                print("Task completed!")
            else:
                print("Invalid number.")

        elif choice == "6":
            print("Thank you!")
            break

        else:
            print("Wrong choice!")




if __name__ == "__main__":
    try:
        import tkinter
        _probe = tkinter.Tk()  
        _probe.destroy()
        run_gui()
    except Exception:
        
        run_console()
