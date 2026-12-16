from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# SQL - Table banana
def init_db():
    conn = sqlite3.connect('database.db')
    conn.execute('''CREATE TABLE IF NOT EXISTS students
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT, present INTEGER, marks INTEGER)''')
    conn.commit()
    conn.close()

init_db()

# 1. HOME - Sab dikhana (Logic - Python, Design - HTML)
@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    rows = conn.execute('SELECT * FROM students').fetchall()
    conn.close()
    # Row ko dict me badalna + present ko true/false me badalna
    students = []
    for r in rows:
        d = dict(r)
        d['present'] = True if d['present'] == 1 else False
        students.append(d)
    return render_template('index.html', students=students)

# 2. ADD - Naya Student (Tera Option 0 wala logic)
@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    marks = int(request.form['marks'])
    present = int(request.form['present'])
    
    conn = sqlite3.connect('database.db')
    conn.execute('INSERT INTO students (name, present, marks) VALUES (?, ?, ?)', (name, present, marks))
    conn.commit()
    conn.close()
    return redirect('/')

# 3. DELETE - Student hatana (Tera Option 5 wala logic)
@app.route('/delete/<int:id>')
def delete(id):
    conn = sqlite3.connect('database.db')
    conn.execute('DELETE FROM students WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return redirect('/')

# 4. SEARCH - Naam se dhundhna (Tera Option 4 wala logic)
@app.route('/search')
def search():
    q = request.args.get('q', '')
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    students = conn.execute("SELECT * FROM students WHERE name LIKE ?", ('%'+q+'%',)).fetchall()
    conn.close()
    return render_template('index.html', students=students)

@app.route('/edit/<int:id>', methods=['POST'])
def edit(id):
    name = request.form['name']
    marks = int(request.form['marks'])
    present = int(request.form['present'])
    conn = sqlite3.connect('database.db')
    conn.execute('UPDATE students SET name=?, present=?, marks=? WHERE id=?', (name, present, marks, id))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True)