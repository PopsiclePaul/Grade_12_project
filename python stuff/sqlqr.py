import mysql.connector
import pyqrcode
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import smtplib

DB_CONFIG = {
    'user': 'root',          # Change to your MySQL username
    'password': '250207',  # Change to your MySQL password
    'host': 'localhost',     # Change if your MySQL server is on a different host
    'database': 'hello_world',  # Ensure this database exists or use your own database name
}

def connect_db():
    """Connect to the MySQL database and return the connection and cursor."""
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    return conn, cursor

def fetch_data_from_sql(mail):
    strFrom = 'kadaafuera@gmail.com'
    EMAIL_PASSWORD = 'gspd dizp lzdz hiyv'

    conn,cursor = connect_db()
    cursor.execute('select * from student where email_id="%s" and user_pwd="%s";'%(mail,pwd))
    sqldata = cursor.fetchall()
    return sqldata, strFrom, EMAIL_PASSWORD, mail

def generate_QR():
    data, strFrom, EMAIL_PASSWORD, mail = fetch_data_from_sql(mail)
    if len(mail) != 0:
        qr = pyqrcode.create(data)
        qr.png('myqr.png', scale=6)

def send_email():
    data, strFrom, EMAIL_PASSWORD, mail = fetch_data_from_sql(mail)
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
