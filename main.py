import sqlite3
from tkinter import *
from tkinter import messagebox, ttk

# ------------------ Database Functions ------------------

def connect_db():
    conn = sqlite3.connect("student.db")
    return conn

def add_student():
    if name_var.get() == "" or roll_var.get() == "":
        messagebox.showerror("Error", "Name and Roll No. are required!")
        return

    conn = connect_db()
    c = conn.cursor()

    try:
        c.execute("INSERT INTO students (name, roll, branch, semester) VALUES (?, ?, ?, ?)",
                  (name_var.get(), roll_var.get(), branch_var.get(), semester_var.get()))
        conn.commit()
        messagebox.showinfo("Success", "Student added successfully!")
        fetch_students()
    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Roll number already exists!")
    finally:
        conn.close()

def fetch_students():
    conn = connect_db()
    c = conn.cursor()

    c.execute("SELECT * FROM students")
    rows = c.fetchall()
    student_table.delete(*student_table.get_children())

    for row in rows:
        student_table.insert("", END, values=row)

    conn.close()

def delete_student():
    selected = student_table.focus()
    if selected == "":
        messagebox.showwarning("Warning", "Please select a student to delete!")
        return

    values = student_table.item(selected, "values")
    student_id = values[0]

    conn = connect_db()
    c = conn.cursor()
    c.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Student deleted!")
    fetch_students()

def update_student():
    selected = student_table.focus()
    if selected == "":
        messagebox.showwarning("Warning", "Please select a student to update!")
        return

    values = student_table.item(selected, "values")
    student_id = values[0]

    conn = connect_db()
    c = conn.cursor()

    c.execute("UPDATE students SET name=?, roll=?, branch=?, semester=? WHERE id=?",
              (name_var.get(), roll_var.get(), branch_var.get(), semester_var.get(), student_id))

    conn.commit()
    conn.close()

    messagebox.showinfo("Success", "Student updated!")
    fetch_students()

def search_student():
    conn = connect_db()
    c = conn.cursor()

    query = f"%{search_var.get()}%"
    c.execute("SELECT * FROM students WHERE name LIKE ? OR roll LIKE ?", (query, query))
    rows = c.fetchall()

    student_table.delete(*student_table.get_children())
    for row in rows:
        student_table.insert("", END, values=row)

    conn.close()

# ------------------ GUI ------------------

root = Tk()
root.title("Student Management System")
root.geometry("800x600")
root.config(bg="#e3f2fd")

title = Label(root, text="Student Management System", font=("Arial", 22, "bold"), bg="#42a5f5", fg="white")
title.pack(fill=X)

# Input Frame
input_frame = Frame(root, bg="#bbdefb", padx=10, pady=10)
input_frame.pack(fill=X)

name_var = StringVar()
roll_var = StringVar()
branch_var = StringVar()
semester_var = StringVar()
search_var = StringVar()

Label(input_frame, text="Name:", font=("Arial", 12), bg="#bbdefb").grid(row=0, column=0)
Entry(input_frame, textvariable=name_var, width=25).grid(row=0, column=1, padx=10, pady=5)

Label(input_frame, text="Roll No:", font=("Arial", 12), bg="#bbdefb").grid(row=0, column=2)
Entry(input_frame, textvariable=roll_var, width=25).grid(row=0, column=3, padx=10, pady=5)

Label(input_frame, text="Branch:", font=("Arial", 12), bg="#bbdefb").grid(row=1, column=0)
Entry(input_frame, textvariable=branch_var, width=25).grid(row=1, column=1, padx=10, pady=5)

Label(input_frame, text="Semester:", font=("Arial", 12), bg="#bbdefb").grid(row=1, column=2)
Entry(input_frame, textvariable=semester_var, width=25).grid(row=1, column=3, padx=10, pady=5)

# Buttons
btn_frame = Frame(root, bg="#e3f2fd")
btn_frame.pack(fill=X, pady=10)

Button(btn_frame, text="Add", command=add_student, width=12, bg="#43a047", fg="white").grid(row=0, column=0, padx=10)
Button(btn_frame, text="Update", command=update_student, width=12, bg="#1e88e5", fg="white").grid(row=0, column=1, padx=10)
Button(btn_frame, text="Delete", command=delete_student, width=12, bg="#e53935", fg="white").grid(row=0, column=2, padx=10)
Button(btn_frame, text="Show All", command=fetch_students, width=12, bg="#6d4c41", fg="white").grid(row=0, column=3, padx=10)

Label(btn_frame, text="Search:", bg="#e3f2fd", font=("Arial", 12)).grid(row=1, column=0, pady=10)
Entry(btn_frame, textvariable=search_var, width=30).grid(row=1, column=1)
Button(btn_frame, text="Search", command=search_student, width=12, bg="#00897b", fg="white").grid(row=1, column=2, padx=10)

# Table
table_frame = Frame(root)
table_frame.pack(fill=BOTH, expand=True)

scroll_y = Scrollbar(table_frame, orient=VERTICAL)
student_table = ttk.Treeview(table_frame, columns=("ID", "Name", "Roll", "Branch", "Semester"),
                             yscrollcommand=scroll_y.set)

scroll_y.pack(side=RIGHT, fill=Y)
scroll_y.config(command=student_table.yview)

student_table.heading("ID", text="ID")
student_table.heading("Name", text="Name")
student_table.heading("Roll", text="Roll No")
student_table.heading("Branch", text="Branch")
student_table.heading("Semester", text="Semester")

student_table['show'] = 'headings'
student_table.pack(fill=BOTH, expand=True)

student_table.column("ID", width=50)
student_table.column("Name", width=200)
student_table.column("Roll", width=100)
student_table.column("Branch", width=120)
student_table.column("Semester", width=80)

fetch_students()
root.mainloop()

