from flask import Flask, render_template, session, redirect, url_for
import pymysql

app = Flask(__name__)
app.secret_key = 'q1w2e3'

@app.route("/")
def home():
    return render_template("index.html")

@app.route('/save/<num>')
def up(num):
    if "nums" not in session:
        session["nums"] = []
    session["nums"].append(num)
    session.modified = True
    print(session)

    conn = pymysql.connect(host='localhost', user='eunchong', password='q1w2e3', db='study')
    cur = conn.cursor()
    cur.execute("create table if not exists numcount (id int auto_increment primary key, num int not null, insert_at datetime not null)")
    cur.execute("insert into numcount(num) values(%s)", (num,))
    conn.commit()
    conn.close()
    return redirect(url_for("home"))

if __name__ == '__main__':
  app.run(host='0.0.0.0')
