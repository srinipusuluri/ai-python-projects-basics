import sqlite3  # Standard-library SQLite database
database = sqlite3.connect("contacts.db")  # Open or create database file
database.execute("CREATE TABLE IF NOT EXISTS contacts (name TEXT, phone TEXT)")  # Create table once
name = input("Contact name: ")  # Read contact name
phone = input("Phone number: ")  # Read phone number
database.execute("INSERT INTO contacts VALUES (?, ?)", (name, phone))  # Save safely with placeholders
database.commit()  # Save database changes
rows = database.execute("SELECT name, phone FROM contacts")  # Read all contacts
for row in rows:  # Loop over results
    print(row[0], "-", row[1])  # Display name and phone
database.close()  # Close database connection
