import sqlite3
import datetime

db = 'db.sqlite3'
conn = sqlite3.connect(db)
cur = conn.cursor()
try:
    cur.execute("INSERT INTO django_migrations(app, name, applied) VALUES (?, ?, ?)", ('mainapp','0001_initial', datetime.datetime.now()))
    conn.commit()
    print('Inserted mainapp.0001_initial into django_migrations')
except Exception as e:
    print('Error:', e)
finally:
    conn.close()
