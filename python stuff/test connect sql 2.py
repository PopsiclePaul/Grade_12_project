import mysql.connector
from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from ttkthemes import ThemedStyle
import re

# MySQL configuration
DB_CONFIG = {
    'user': 'root',          # Change to your MySQL username
    'password': '0013',  # Change to your MySQL password
    'host': 'localhost',     # Change if your MySQL server is on a different host
    'database': 'pithujay',  # Ensure this database exists or use your own database name
}

def connect_db():
    """Connect to the MySQL database and return the connection and cursor."""
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    return conn, cursor

def initialize_db():
    """Initialize the database with table if not already present."""
    conn, cursor = connect_db()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS registrations (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        course VARCHAR(20),
        contact_number VARCHAR(15),
        email_id VARCHAR(100),
        address TEXT
    )
    ''')
    conn.commit()
    conn.close()

def clear_form():
    """Clear all entry fields in the form."""
    name_field.delete(0, END)
    course_field.delete(0, END)
    contact_no_field.delete(0, END)
    email_id_field.delete(0, END)
    address_field.delete(0, END)

def insert_data():
    """Insert data into the MySQL database."""
    if not (name_field.get() and course_field.get() and contact_no_field.get() and email_id_field.get() and address_field.get()):
        messagebox.showwarning("Input Error", "Please fill in all fields.")
        return

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email_id_field.get()):
        messagebox.showwarning("Input Error", "Invalid email address.")
        return

    conn, cursor = connect_db()
    try:
        cursor.execute('''
        INSERT INTO registrations (name, course, contact_number, email_id, address)
        VALUES (%s, %s, %s, %s, %s)
        ''', (name_field.get(), course_field.get(), contact_no_field.get(), email_id_field.get(), address_field.get()))
        conn.commit()
        messagebox.showinfo("Success", "Registration successful!")
    except mysql.connector.Error as e:
        messagebox.showerror("Database Error", f"An error occurred: {e}")
    finally:
        conn.close()
        clear_form()

if __name__ == "__main__":
    root = Tk()
    root.title("Registration Form")
    root.geometry("500x300")

    style = ThemedStyle(root)
    style.set_theme("black")

    initialize_db()

    frame = ttk.Frame(root)
    frame.pack(padx=20, pady=20)

    labels = ['Name', 'Course', 'Contact No.', 'Email id', 'Address']
    entry_fields = []

    for i, label_text in enumerate(labels):
        label = ttk.Label(frame, text=label_text, style="TLabel", foreground="white")
        label.grid(row=i, column=0, padx=5, pady=5)
        entry = ttk.Entry(frame, style="TEntry")
        entry.grid(row=i, column=1, padx=5, pady=5)
        entry_fields.append(entry)

    name_field, course_field, contact_no_field, email_id_field, address_field = entry_fields

    submit = ttk.Button(frame, text="Submit", command=insert_data, style="TButton")
    submit.grid(row=5, columnspan=2, padx=5, pady=10)

    root.mainloop()
