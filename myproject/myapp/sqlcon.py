import mysql.connector
from mysql.connector import Error
import logging
import bcrypt  # Import bcrypt for hashing passwords

# MySQL configuration
DB_CONFIG = {
    'user': 'root',
    'password': '1234',
    'host': 'localhost',
    'database': 'pithujay',
}

# Setup logging
logging.basicConfig(level=logging.DEBUG)

def connect_db(database=None):
    """Connect to the MySQL database and return the connection and cursor."""
    try:
        # Connect without specifying database if creating it
        conn = mysql.connector.connect(
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            host=DB_CONFIG['host'],
            database=database
        )
        cursor = conn.cursor()
        return conn, cursor
    except Error as e:
        logging.error(f"Error connecting to MySQL database: {e}")
        raise

def initialize_db():
    """Initialize the database and table if not already present."""
    conn, cursor = connect_db()
    try:
        # Create database if it does not exist
        cursor.execute("CREATE DATABASE IF NOT EXISTS pithujay")
        conn.commit()
        logging.info("Database 'pithujay' created or already exists.")

        # Now connect to the specific database
        conn, cursor = connect_db('pithujay')

        # Create table if it does not exist
        cursor.execute('''
        CREATE TABLE IF NOT EXISTS Registrations (
            id INT AUTO_INCREMENT PRIMARY KEY,
            name VARCHAR(100),
            
            course VARCHAR(20),
            contact_number VARCHAR(15),
            email_id VARCHAR(100),
            address TEXT,
            user_pwd VARCHAR(255)  
        )
        ''') #class_field
        conn.commit()
        logging.info("Table 'Registrations' created or already exists.")
    except Error as e:
        logging.error(f"Error initializing database: {e}")
    finally:
        cursor.close()
        conn.close()

def insert_data(name, course, contactno, email, address, pwd): #class_field
    """Insert data into the MySQL database."""
    conn, cursor = connect_db('pithujay')
    try:
        # Hash the password before inserting
        hashed_pwd = bcrypt.hashpw(pwd.encode('utf-8'), bcrypt.gensalt())
        
        cursor.execute('''
        INSERT INTO Registrations (name, course, contact_number, email_id, address, user_pwd) 
        VALUES (%s, %s, %s, %s, %s, %s)
        ''', (name,course, contactno, email, address, hashed_pwd)) #class_field
        
        conn.commit()
        logging.info("Data inserted successfully.")
    except Error as e:
        logging.error(f"Error inserting data: {e}")
    finally:
        cursor.close()
        conn.close()

# Initialize database and table
initialize_db()
