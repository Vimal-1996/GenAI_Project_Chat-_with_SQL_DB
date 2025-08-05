# -*- coding: utf-8 -*-
"""
Created on Sun Aug  3 11:24:11 2025

@author: User
"""

import os
import sqlite3
import time
from dotenv import load_dotenv
import pymysql

load_dotenv(dotenv_path=".env.backup", override=True)


time.sleep(10)



# Connect to MySQL Docker container
connection = pymysql.connect(
    host="localhost",         # Since you're port-mapping to 3306
    port=3306,
    user="myuser",
    password="mypass",
    database="mydb"
)

# Create a cursor and run a query
cursor = connection.cursor()
table_info = """
create table IF NOT EXISTS STUDENT(NAME VARCHAR(25),
                     SECTION VARCHAR(10),
                     MARKS INT)

"""
cursor.execute(table_info)

cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Vimal", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Vishal", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Rohith", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Abin", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("John", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Vishnu", "Computer", '10'))
cursor.execute("INSERT INTO STUDENT (NAME, SECTION, MARKS) VALUES(%s, %s, %s)", ("Nishant", "Computer", '10'))

connection.commit()

print("The inserted records are")
data = cursor.execute('''SELECT * FROM STUDENT''')
print(data)

for table in cursor.fetchall():
    print(table)

# Close the connection
cursor.close()
connection.close()
