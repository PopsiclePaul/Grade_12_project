import tkinter as tk
from tkinter import messagebox, Label, Entry, Button
import pyqrcode
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import smtplib
import openpyxl
from PIL import Image, ImageTk

def get_entry_data():
    return entry.get()

def fetch_data_from_excel(mail):
    data = ''
    strFrom = 'kadaafuera@gmail.com'
    EMAIL_PASSWORD = 'gspd dizp lzdz hiyv'
    path = r'D:\Shashank Sudheer\Shashank XI\TKinter\tkinter project\python stuff\registry database.xlsx'
    
    wb_obj = openpyxl.load_workbook(path)
    sheet_obj = wb_obj.active
    max_row = sheet_obj.max_row
    max_col = sheet_obj.max_column

    for i in range(1, max_row + 1):
        cell_obj = sheet_obj.cell(row=i, column=4)
        if cell_obj.value == mail:
            for j in range(1, max_col + 1):
                cell_obj = sheet_obj.cell(row=i, column=j)
                cell_obj2 = sheet_obj.cell(row=1, column=j)
                data = data + " \n " + str(cell_obj2.value) + " : " + str(cell_obj.value)
            break
    return data, strFrom, EMAIL_PASSWORD, mail

def generate_QR():
    data = get_entry_data()
    mail = data.strip()
    print(mail)
    data, strFrom, EMAIL_PASSWORD, mail = fetch_data_from_excel(mail)
    if len(mail) != 0:
        qr = pyqrcode.create(data)
        qr.png('myqr.png', scale=6)
        display_code()
    else:
        messagebox.showwarning('warning', 'All fields are Required')

def display_code():
    img = Image.open('myqr.png')
    img = img.resize((200, 200))
    img = ImageTk.PhotoImage(img)
    img_lbl.config(image=img)
    img_lbl.image = img
    output.config(text="QR code of " + entry.get())

def send_email():
    data = get_entry_data()
    mail = data.strip()
    data, strFrom, EMAIL_PASSWORD, mail = fetch_data_from_excel(mail)
    msgRoot = MIMEMultipart('related')
    msgRoot['Subject'] = 'Database Data'
    msgRoot['From'] = strFrom
    msgRoot['To'] = mail
    msgRoot.preamble = 'This is a multi-part message in MIME format.'

    msgAlternative = MIMEMultipart('alternative')
    msgRoot.attach(msgAlternative)

    msgText = MIMEText('This is the alternative plain text message.')
    msgAlternative.attach(msgText)

    msgText = MIMEText('<b>This is the qr code of your requried data.<br><img src="cid:image1"><br>', 'html')
    msgAlternative.attach(msgText)

    fp = open('myqr.png', 'rb')
    msgImage = MIMEImage(fp.read())
    fp.close()

    msgImage.add_header('Content-ID', '<image1>')
    msgRoot.attach(msgImage)

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(strFrom, EMAIL_PASSWORD)
        smtp.sendmail(strFrom, mail, msgRoot.as_string())

    messagebox.showinfo('Success', 'Email has been sent successfully!')

tk = tk.Tk()
tk.title("QR Generator")
tk.config(bg='#333333') 

lbl = Label(tk, text='Enter Text/URL', bg="#212121", fg="white", padx=20, pady=10, font=("Arial", 18, "bold"))
lbl.pack()

entry = Entry(tk, width=50, font=("Arial", 14))
entry.pack()

button_generate = Button(tk, text="Generate QR", width=20, command=generate_QR, font=("Arial", 14, "bold"), bg="#FF6F00", fg="white")
button_generate.pack(padx=10, pady=10)

img_lbl = Label(tk, bg='#424242', relief='solid', borderwidth=1)
img_lbl.pack()

output = Label(tk, text="", bg="#212121", fg="white", font=("Arial", 14))
output.pack()

button_send_email = Button(tk, text="Send Email", width=20, command=send_email, font=("Arial", 14, "bold"), bg="#FF6F00", fg="white")
button_send_email.pack(padx=10, pady=10)

tk.mainloop()
