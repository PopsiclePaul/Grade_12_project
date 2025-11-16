import mysql.connector
import pyqrcode
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
import smtplib
import os
from django.conf import settings

DB_CONFIG = {
    'user': 'root',          # Change to your MySQL username
    'password': '1234',  # Change to your MySQL password
    'host': 'localhost',     # Change if your MySQL server is on a different host
    'database': 'pithujay',  # Ensure this database exists or use your own database name
}

def connect_db():
    """Connect to the MySQL database and return the connection and cursor."""
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()
    return conn, cursor

def fetch_data_from_sql(email, password):
    strFrom = 'kadaafuera@gmail.com'
    EMAIL_PASSWORD = 'gspd dizp lzdz hiyv'

    conn, cursor = connect_db()
    cursor.execute('SELECT * FROM registrations WHERE email_id="%s" AND user_pwd="%s";'%(email, password))
    sqldata = cursor.fetchall()
    conn.close()
    return sqldata, strFrom, EMAIL_PASSWORD

import os
import pyqrcode
from django.conf import settings

def generate_QR(email, password):
    """Generate a QR code if the password matches."""
    data, _, _ = fetch_data_from_sql(email, password)
    if data:
        qr_data = str(data)  
        qr = pyqrcode.create(qr_data)
        
        # Create path for QR code image
        qr_image_filename = 'myqr.png'
        qr_image_path = os.path.join(settings.MEDIA_ROOT, qr_image_filename)
        
        # Ensure directory exists
        os.makedirs(os.path.dirname(qr_image_path), exist_ok=True)
        
        # Save QR code image
        qr.png(qr_image_path, scale=6)
        
        # Return the filename to construct the URL
        return qr_image_filename
    else:
        return None


def send_email(email, password):
    data, strFrom, EMAIL_PASSWORD = fetch_data_from_sql(email, password)
    if data:
        qr_image_path = generate_QR(email, password)
        if qr_image_path and os.path.exists(qr_image_path):
            msgRoot = MIMEMultipart('related')
            msgRoot['Subject'] = 'Database Data'
            msgRoot['From'] = strFrom
            msgRoot['To'] = email
            msgRoot.preamble = 'This is a multi-part message in MIME format.'

            msgAlternative = MIMEMultipart('alternative')
            msgRoot.attach(msgAlternative)

            msgText = MIMEText('This is the alternative plain text message.')
            msgAlternative.attach(msgText)

            msgText = MIMEText('<b>This is the QR code of your required data.<br><img src="cid:image1"><br>', 'html')
            msgAlternative.attach(msgText)

            with open(qr_image_path, 'rb') as fp:
                msgImage = MIMEImage(fp.read())

            msgImage.add_header('Content-ID', '<image1>')
            msgRoot.attach(msgImage)

            with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
                smtp.login(strFrom, EMAIL_PASSWORD)
                smtp.sendmail(strFrom, email, msgRoot.as_string())
        else:
            raise FileNotFoundError(f"QR code image not found at {qr_image_path}")
