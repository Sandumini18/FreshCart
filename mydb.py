import mysql.connector

database = mysql.connector.connect(
    host = 'localhost',
    user = 'username',
    password = 'password'

)

cursorObject = database.cursor()

cursorObject.execute("CREATE DATABASE grocery_db")
