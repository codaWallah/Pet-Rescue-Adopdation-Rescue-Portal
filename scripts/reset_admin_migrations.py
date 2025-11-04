import sqlite3

db='db.sqlite3'
conn=sqlite3.connect(db)
cur=conn.cursor()
try:
    # Drop admin tables if they exist
    cur.execute("DROP TABLE IF EXISTS django_admin_log")
    # Remove admin migration records
    cur.execute("DELETE FROM django_migrations WHERE app='admin'")
    conn.commit()
    print('Dropped django_admin_log and removed admin migration records')
except Exception as e:
    print('Error:', e)
finally:
    conn.close()
