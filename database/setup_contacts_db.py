import sqlite3
import os

db_file = 'whatsapp_contacts.db'
new_db_created = not os.path.exists(db_file)

conn = sqlite3.connect(db_file)
c = conn.cursor()

# Drop and recreate the contacts table
c.execute('DROP TABLE IF EXISTS contacts')
c.execute('''
    CREATE TABLE contacts (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        message TEXT NOT NULL
    )
''')

contacts = [
    ('SHIVA CSD B ACE', 'Hello Mowa, how are you?'),
    ('Varun RPA', 'Hello Varun, how are you?'),
    ('Maa', 'Hi Maa, sending automated message.'),
    ('Ajay', 'Hi AJJI, sending automated message.'),
    ('Potti Vikas CSD ACE', 'Hello Vikas, how are you?'),
    ('Karan Anna', 'Hello Anna, how are you?')
]

c.executemany('INSERT INTO contacts (name, message) VALUES (?, ?)', contacts)

conn.commit()
conn.close()

if new_db_created:
    print("New database created and populated with sample data.")
else:
    print("Existing database refreshed and populated.")
