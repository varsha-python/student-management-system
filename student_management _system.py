import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3

# Database Connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create Student Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")
conn.commit()


# Add Student Function
def add_student():
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    course = course_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not age or not course or not email:
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Error", "Enter a valid age")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Enter a valid email")
        return

    cursor.execute(
        "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
        (name, int(age), course, email)
    )
    conn.commit()

    clear_fields()
    view_students()
    messagebox.showinfo("Success", "Student added successfully!")


# View Students Function
def view_students():
    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("SELECT * FROM students ORDER BY id")
    records = cursor.fetchall()

    for record in records:
        tree.insert("", tk.END, values=record)


# Clear Fields Function
def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)


# Select Student Function
def select_student(event):
    selected = tree.focus()

    if selected:
        values = tree.item(selected, "values")

        clear_fields()
        name_entry.insert(0, values[1])
        age_entry.insert(0, values[2])
        course_entry.insert(0, values[3])
        email_entry.insert(0, values[4])


# Update Student Function
def update_student():
    selected = tree.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student first")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    course = course_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not age or not course or not email:
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror("Error", "Enter a valid age")
        return

    if "@" not in email or "." not in email:
        messagebox.showerror("Error", "Enter a valid email")
        return

    cursor.execute("""
        UPDATE students
        SET name=?, age=?, course=?, email=?
        WHERE id=?
    """, (name, int(age), course, email, student_id))

    conn.commit()
    clear_fields()
    view_students()
    messagebox.showinfo("Success", "Student updated successfully!")


# Delete Student Function
def delete_student():
    selected = tree.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student first")
        return

    values = tree.item(selected, "values")
    student_id = values[0]

    confirm = messagebox.askyesno(
        "Confirm", "Are you sure you want to delete this student?"
    )

    if confirm:
        cursor.execute(
            "DELETE FROM students WHERE id=?", (student_id,)
        )
        conn.commit()

        clear_fields()
        view_students()
        messagebox.showinfo("Success", "Student deleted successfully!")


# Search Student Function
def search_student():
    keyword = search_entry.get().strip()

    for item in tree.get_children():
        tree.delete(item)

    cursor.execute("""
        SELECT * FROM students
        WHERE name LIKE ? OR course LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    records = cursor.fetchall()

    for record in records:
        tree.insert("", tk.END, values=record)


# Main Window
root = tk.Tk()
root.title("Student Management System")
root.geometry("850x600")
root.configure(bg="#eaf2f8")

# Heading
heading = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 20, "bold"),
    bg="#eaf2f8",
    fg="#154360"
)
heading.pack(pady=15)

# Input Frame
form_frame = tk.Frame(root, bg="#eaf2f8")
form_frame.pack(pady=10)

# Input Fields
tk.Label(form_frame, text="Student Name:", bg="#eaf2f8").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)
name_entry = tk.Entry(form_frame, width=30)
name_entry.grid(row=0, column=1, padx=10)

tk.Label(form_frame, text="Age:", bg="#eaf2f8").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)
age_entry = tk.Entry(form_frame, width=30)
age_entry.grid(row=1, column=1, padx=10)

tk.Label(form_frame, text="Course:", bg="#eaf2f8").grid(
    row=2, column=0, padx=10, pady=8, sticky="w"
)
course_entry = tk.Entry(form_frame, width=30)
course_entry.grid(row=2, column=1, padx=10)

tk.Label(form_frame, text="Email:", bg="#eaf2f8").grid(
    row=3, column=0, padx=10, pady=8, sticky="w"
)
email_entry = tk.Entry(form_frame, width=30)
email_entry.grid(row=3, column=1, padx=10)

# Buttons
button_frame = tk.Frame(root, bg="#eaf2f8")
button_frame.pack(pady=10)

tk.Button(
    button_frame, text="Add Student", width=15,
    command=add_student, bg="#27ae60", fg="white"
).grid(row=0, column=0, padx=5)

tk.Button(
    button_frame, text="View Students", width=15,
    command=view_students, bg="#2980b9", fg="white"
).grid(row=0, column=1, padx=5)

tk.Button(
    button_frame, text="Update Student", width=15,
    command=update_student, bg="#f39c12", fg="white"
).grid(row=0, column=2, padx=5)

tk.Button(
    button_frame, text="Delete Student", width=15,
    command=delete_student, bg="#c0392b", fg="white"
).grid(row=0, column=3, padx=5)

tk.Button(
    button_frame, text="Clear", width=12,
    command=clear_fields
).grid(row=0, column=4, padx=5)

# Search Frame
search_frame = tk.Frame(root, bg="#eaf2f8")
search_frame.pack(pady=12)

tk.Label(
    search_frame, text="Search Name/Course:",
    bg="#eaf2f8"
).pack(side=tk.LEFT, padx=5)

search_entry = tk.Entry(search_frame, width=25)
search_entry.pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame, text="Search",
    command=search_student, bg="#8e44ad", fg="white"
).pack(side=tk.LEFT, padx=5)

tk.Button(
    search_frame, text="Show All",
    command=view_students
).pack(side=tk.LEFT, padx=5)

# Student Table
columns = ("ID", "Name", "Age", "Course", "Email")

tree = ttk.Treeview(
    root, columns=columns, show="headings", height=12
)

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=150, anchor="center")

tree.pack(padx=15, pady=15, fill="x")

tree.bind("<<TreeviewSelect>>", select_student)

# Display Existing Records
view_students()

# Start Application
root.mainloop()

# Close Database when application exits
conn.close()