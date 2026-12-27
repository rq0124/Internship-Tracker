import sqlite3

connection = sqlite3.connect("internships.db")

cursor = connection.cursor()

cursor.execute("""
            Create TABLE IF NOT EXISTS internships (
               id INTEGER PRIMARY KEY AUTOINCREMENT, 
               company TEXT, 
               position TEXT, 
               location TEXT, 
               status TEXT,
               date_applied DATE,
               description TEXT)
               """);

def add_internship(company, position, location, status, date_applied, description):
    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()
    
    cursor.execute(""" 
        INSERT INTO internships 
            (company, position, location, status, date_applied, description)
            VALUES (?, ?, ?, ?, ?, ?)
                   """,
                   (company, position, location, status, date_applied, description))

    connection.commit()
    connection.close()


def get_internship(): 
    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()

    cursor.execute("""SELECT * FROM internships""")

    internships = cursor.fetchall()

    connection.close()
    
    return internships

def update_status(internship_id, new_status):
    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()

    cursor.execute("""UPDATE internships
                   SET status = ?
                   WHERE id = ?""",
                   (new_status, internship_id))
    
    connection.commit()
    connection.close()

def delete_internship(internship_id):
    connection = sqlite3.connect("internships.db")
    cursor = connection.cursor()

    cursor.execute("""DELETE FROM internships
                   WHERE id = ?""",
                   (internship_id,))
    
    connection.commit()
    connection.close()

connection.commit()
connection.close()