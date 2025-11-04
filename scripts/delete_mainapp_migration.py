import sqlite3

db = 'db.sqlite3'
conn = sqlite3.connect(db)
cur = conn.cursor()
try:
    cur.execute("DELETE FROM django_migrations WHERE app=? AND name=?", ('mainapp','0001_initial'))
    conn.commit()
    print('Deleted mainapp.0001_initial from django_migrations')
except Exception as e:
    print('Error:', e)
finally:
    conn.close()
