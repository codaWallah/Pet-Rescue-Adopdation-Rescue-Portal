import sqlite3
conn=sqlite3.connect('db.sqlite3')
cur=conn.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
print('tables:')
print(sorted([r[0] for r in cur.fetchall()]))
print('\nrows in django_migrations:')
try:
    cur.execute("SELECT app, name FROM django_migrations ORDER BY app, name")
    for r in cur.fetchall():
        print(r)
except Exception as e:
    print('Could not read django_migrations:', e)
conn.close()
