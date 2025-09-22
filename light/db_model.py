import pymysql

conn = pymysql.connect(host='localhost', user="root", password="q1w2e3", db="study_db")
cur = conn.cursor()

def add_status(status):
    cur.execute("insert into status(name) values ('{0}')".format(status))
    conn.commit()

