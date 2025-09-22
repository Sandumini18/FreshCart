import mysql.connector

database = mysql.connector.connect(
    host = 'localhost',
    user = 'root',
    password = 'Nikini'

)

cursorObject = database.cursor()

cursorObject.execute("CREATE DATABASE grocery_db")
