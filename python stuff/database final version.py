from openpyxl import *
from tkinter import *
from tkinter import ttk
from ttkthemes import ThemedStyle

wb = load_workbook(r'D:\Shashank Sudheer\Shashank XI\TKinter\tkinter project\python stuff\registry database.xlsx')

sheet = wb.active

def excel():
    sheet.column_dimensions['A'].width = 35
    sheet.column_dimensions['B'].width = 35
    sheet.column_dimensions['C'].width = 35
    sheet.column_dimensions['D'].width = 35
    sheet.column_dimensions['E'].width = 35

    sheet.cell(row=1, column=1).value = "Name"
    sheet.cell(row=1, column=2).value = "Course"
    sheet.cell(row=1, column=3).value = "Contact Number"
    sheet.cell(row=1, column=4).value = "Email id"
    sheet.cell(row=1, column=5).value = "Address"

def clear():
    name_field.delete(0, END)
    course_field.delete(0, END)
    contact_no_field.delete(0, END)
    email_id_field.delete(0, END)
    address_field.delete(0, END)

def insert():
    if (name_field.get() == "" and
        course_field.get() == "" and
        contact_no_field.get() == "" and
        email_id_field.get() == "" and
        address_field.get() == ""):
        print("empty input")
    else:
        current_row = sheet.max_row
        current_column = sheet.max_column

        sheet.cell(row=current_row + 1, column=1).value = name_field.get()
        sheet.cell(row=current_row + 1, column=2).value = course_field.get()
        sheet.cell(row=current_row + 1, column=3).value = contact_no_field.get()
        sheet.cell(row=current_row + 1, column=4).value = email_id_field.get()
        sheet.cell(row=current_row + 1, column=5).value = address_field.get()

        wb.save(r'D:\Shashank Sudheer\Shashank XI\TKinter\tkinter project\python stuff\registry database.xlsx')

        name_field.focus_set()
        clear()

if __name__ == "__main__":
    root = Tk()
    root.title("Registration Form")
    root.geometry("500x300")

    style = ThemedStyle(root)
    style.set_theme("black")  

    excel()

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

    submit = ttk.Button(frame, text="Submit", command=insert, style="TButton")
    submit.grid(row=5, columnspan=2, padx=5, pady=10)

    root.mainloop()


