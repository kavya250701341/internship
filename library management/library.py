!pip install flask

from flask import Flask, request, redirect, session
from IPython.display import display, HTML
from google.colab.output import eval_js
from threading import Thread
from datetime import date, datetime
import sqlite3

app = Flask(__name__)
app.secret_key = "library_secret_2026"

# DATABASE
def db():
    con = sqlite3.connect("advanced_library.db")
    con.row_factory = sqlite3.Row
    return con

def setup():
    con = db()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS books(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT,
        author TEXT,
        category TEXT,
        year TEXT,
        quantity INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        email TEXT,
        department TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS loans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER,
        student_id INTEGER,
        issue_date TEXT,
        due_date TEXT,
        return_date TEXT,
        fine INTEGER DEFAULT 0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        message TEXT,
        rating INTEGER
    )
    """)

    cur.execute("SELECT COUNT(*) FROM books")
    if cur.fetchone()[0] == 0:
        cur.executemany("""
        INSERT INTO books(title,author,category,year,quantity)
        VALUES(?,?,?,?,?)
        """, [
            ("The Alchemist","Paulo Coelho","Fiction","1988",5),
            ("Wings of Fire","A.P.J. Abdul Kalam","Biography","1999",4),
            ("Python Programming","John Smith","Technology","2022",6),
            ("Harry Potter","J.K. Rowling","Fantasy","1997",3),
            ("Rich Dad Poor Dad","Robert Kiyosaki","Finance","1997",4)
        ])

    cur.execute("SELECT COUNT(*) FROM students")
    if cur.fetchone()[0] == 0:
        cur.executemany("""
        INSERT INTO students(name,email,department)
        VALUES(?,?,?)
        """, [
            ("Arun","arun@gmail.com","CSE"),
            ("Priya","priya@gmail.com","IT"),
            ("Rahul","rahul@gmail.com","ECE")
        ])

    con.commit()
    con.close()

setup()

# CSS DESIGN
style = """
<style>
* {box-sizing:border-box;}
body {
    margin:0;
    font-family:Arial;
    background:#f1f4f9;
    color:#25334a;
}
header {
    background:#142b4d;
    color:white;
    padding:22px;
    text-align:center;
}
nav {
    background:#203e68;
    padding:15px;
    text-align:center;
}
nav a {
    color:white;
    text-decoration:none;
    margin:9px;
    font-size:14px;
    display:inline-block;
}
nav a:hover {color:#61e0ce;}
.container {
    width:92%;
    margin:30px auto;
}
.hero {
    background:linear-gradient(120deg,#193d68,#687de0);
    padding:40px;
    color:white;
    border-radius:15px;
}
.cards {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(180px,1fr));
    gap:20px;
    margin:25px 0;
}
.card {
    background:white;
    padding:24px;
    border-radius:12px;
    box-shadow:0 3px 12px #0001;
}
.card h1 {color:#356bb0;}
.panel {
    background:white;
    padding:25px;
    border-radius:12px;
    margin:22px 0;
    box-shadow:0 3px 12px #0001;
}
input,select,textarea {
    width:100%;
    padding:13px;
    margin:10px 0;
    border:1px solid #ccd5e1;
    border-radius:6px;
}
textarea {height:100px;}
button,.btn {
    background:#285b99;
    color:white;
    padding:11px 18px;
    border:0;
    border-radius:6px;
    cursor:pointer;
    text-decoration:none;
    display:inline-block;
}
button:hover,.btn:hover {background:#142b4d;}
table {
    width:100%;
    border-collapse:collapse;
    background:white;
}
th,td {
    padding:12px;
    text-align:center;
    border-bottom:1px solid #ddd;
}
th {
    background:#203e68;
    color:white;
}
.available {color:green;font-weight:bold;}
.overdue {color:red;font-weight:bold;}
footer {
    background:#142b4d;
    color:white;
    padding:22px;
    text-align:center;
    margin-top:40px;
}
@media(max-width:650px) {
    .container {width:96%;}
    nav a {margin:6px;}
    table {font-size:11px;}
    th,td {padding:6px;}
}
</style>
"""

# COMMON LAYOUT
def layout(content):
    return style + """
    <header>
        <h1>📚 SMART LIBRARY</h1>
        <p>Advanced Library Management System</p>
    </header>

    <nav>
        <a href="/">Home</a>
        <a href="/dashboard">Dashboard</a>
        <a href="/books">Books</a>
        <a href="/add">Add Book</a>
        <a href="/students">Students</a>
        <a href="/issue">Issue Book</a>
        <a href="/history">History</a>
        <a href="/feedback">Feedback</a>
        <a href="/logout">Logout</a>
    </nav>

    <div class="container">
    """ + content + """
    </div>
    <footer>
        <h3>SMART LIBRARY</h3>
        <p>Knowledge is Power | Read Every Day</p>
        <p>© 2026 Library Management System</p>
    </footer>
    """

def login_required():
    return session.get("admin") == True

# LOGIN
@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        if (request.form['username'] == 'admin'
            and request.form['password'] == '1234'):
            session['admin'] = True
            return redirect('/dashboard')

        return layout("""
        <div class="panel">
        <h3>Incorrect username or password!</h3>
        <a href="/login">Try Again</a>
        </div>
        """)

    return layout("""
    <div class="panel">
        <h2>🔐 Admin Login</h2>
        <form method="POST">
            <input name="username" placeholder="Username" required>
            <input name="password" type="password"
            placeholder="Password" required>
            <button>Login</button>
        </form>
    </div>
    """)

# LOGOUT
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/login')

# HOME
@app.route('/')
def home():
    return layout("""
    <div class="hero">
        <h1>Welcome to Smart Library 📚</h1>
        <h3>Your Gateway to Knowledge</h3>
        <p>Explore thousands of books and manage your library easily.</p>
        <a class="btn" href="/books">Explore Books</a>
        <a class="btn" href="/login">Admin Login</a>
    </div>

    <h2>Our Services</h2>
    <div class="cards">
        <div class="card">
            <h1>📖</h1>
            <h3>Book Collection</h3>
            <p>Explore different categories of books.</p>
        </div>
        <div class="card">
            <h1>🎓</h1>
            <h3>Student Management</h3>
            <p>Maintain student records.</p>
        </div>
        <div class="card">
            <h1>📕</h1>
            <h3>Book Tracking</h3>
            <p>Manage book issue and return.</p>
        </div>
        <div class="card">
            <h1>⭐</h1>
            <h3>Feedback</h3>
            <p>Share your library experience.</p>
        </div>
    </div>
    """)

# DASHBOARD
@app.route('/dashboard')
def dashboard():
    if not login_required():
        return redirect('/login')

    con = db()
    cur = con.cursor()

    cur.execute("SELECT COUNT(*) FROM books")
    total = cur.fetchone()[0]

    cur.execute("SELECT COALESCE(SUM(quantity),0) FROM books")
    copies = cur.fetchone()[0]

    cur.execute("""
    SELECT COUNT(*) FROM loans WHERE return_date IS NULL
    """)
    issued = cur.fetchone()[0]

    cur.execute("""
    SELECT COUNT(*) FROM loans
    WHERE return_date IS NULL AND due_date < ?
    """, (str(date.today()),))
    overdue = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM students")
    students = cur.fetchone()[0]

    con.close()

    return layout(f"""
    <h2>📊 Admin Dashboard</h2>

    <div class="cards">
        <div class="card">
            <h3>Book Titles</h3>
            <h1>{total}</h1>
        </div>
        <div class="card">
            <h3>Total Copies</h3>
            <h1>{copies}</h1>
        </div>
        <div class="card">
            <h3>Issued Books</h3>
            <h1>{issued}</h1>
        </div>
        <div class="card">
            <h3>Students</h3>
            <h1>{students}</h1>
        </div>
        <div class="card">
            <h3>Overdue Books</h3>
            <h1>{overdue}</h1>
        </div>
    </div>

    <div class="panel">
        <h2>Quick Actions</h2>
        <a class="btn" href="/add">Add Book</a>
        <a class="btn" href="/students">Add Student</a>
        <a class="btn" href="/issue">Issue Book</a>
        <a class="btn" href="/history">View History</a>
    </div>
    """)

# ADD BOOK
@app.route('/add', methods=['GET','POST'])
def add():
    if not login_required():
        return redirect('/login')

    if request.method == 'POST':
        con = db()
        cur = con.cursor()

        cur.execute("""
        INSERT INTO books(title,author,category,year,quantity)
        VALUES(?,?,?,?,?)
        """, (
            request.form['title'],
            request.form['author'],
            request.form['category'],
            request.form['year'],
            request.form['quantity']
        ))

        con.commit()
        con.close()
        return redirect('/books')

    return layout("""
    <div class="panel">
        <h2>➕ Add New Book</h2>
        <form method="POST">
            <input name="title" placeholder="Book Title" required>
            <input name="author" placeholder="Author Name" required>

            <select name="category" required>
                <option value="">Select Category</option>
                <option>Science</option>
                <option>Technology</option>
                <option>Fiction</option>
                <option>History</option>
                <option>Biography</option>
                <option>Education</option>
            </select>

            <input name="year" placeholder="Published Year" required>
            <input name="quantity" type="number" min="1"
            placeholder="Number of Copies" required>

            <button>Add Book</button>
        </form>
    </div>
    """)

# BOOK COLLECTION
@app.route('/books')
def books():
    keyword = request.args.get('search','')
    category = request.args.get('category','')

    con = db()
    cur = con.cursor()

    cur.execute("""
    SELECT b.*,
    b.quantity - (
        SELECT COUNT(*) FROM loans l
        WHERE l.book_id=b.id AND l.return_date IS NULL
    ) AS available
    FROM books b
    WHERE (b.title LIKE ? OR b.author LIKE ?)
    AND (? = '' OR b.category = ?)
    ORDER BY b.id DESC
    """, ('%'+keyword+'%', '%'+keyword+'%', category, category))

    data = cur.fetchall()
    con.close()

    rows = ""
    for b in data:
        rows += f"""
        <tr>
            <td>{b['id']}</td>
            <td>{b['title']}</td>
            <td>{b['author']}</td>
            <td>{b['category']}</td>
            <td>{b['year']}</td>
            <td>{b['available']}</td>
        </tr>
        """

    return layout("""
    <div class="panel">
        <h2>📚 Book Collection</h2>

        <form method="GET">
            <input name="search" placeholder="Search books or authors"
            value=""" + '"' + keyword + '"' + """>

            <select name="category">
                <option value="">All Categories</option>
                <option>Science</option>
                <option>Technology</option>
                <option>Fiction</option>
                <option>History</option>
                <option>Biography</option>
                <option>Education</option>
            </select>

            <button>Search Books</button>
        </form>

        <table>
        <tr>
            <th>ID</th><th>Title</th><th>Author</th>
            <th>Category</th><th>Year</th><th>Available Copies</th>
        </tr>
    """ + rows + """
        </table>
    </div>
    """)

# STUDENT MANAGEMENT
@app.route('/students', methods=['GET','POST'])
def students():
    if not login_required():
        return redirect('/login')

    con = db()
    cur = con.cursor()

    if request.method == 'POST':
        cur.execute("""
        INSERT INTO students(name,email,department)
        VALUES(?,?,?)
        """, (
            request.form['name'],
            request.form['email'],
            request.form['department']
        ))
        con.commit()

    cur.execute("SELECT * FROM students ORDER BY id DESC")
    data = cur.fetchall()
    con.close()

    rows = ""
    for s in data:
        rows += f"""
        <tr>
            <td>{s['id']}</td>
            <td>{s['name']}</td>
            <td>{s['email']}</td>
            <td>{s['department']}</td>
        </tr>
        """

    return layout("""
    <div class="panel">
        <h2>🎓 Student Registration</h2>
        <form method="POST">
            <input name="name" placeholder="Student Name" required>
            <input name="email" type="email" placeholder="Email" required>
            <input name="department" placeholder="Department" required>
            <button>Register Student</button>
        </form>
    </div>

    <div class="panel">
        <h2>Student Records</h2>
        <table>
        <tr><th>ID</th><th>Name</th><th>Email</th><th>Department</th></tr>
    """ + rows + """
        </table>
    </div>
    """)

# ISSUE BOOK
@app.route('/issue', methods=['GET','POST'])
def issue():
    if not login_required():
        return redirect('/login')

    message = ""

    if request.method == 'POST':
        book_id = request.form['book_id']
        student_id = request.form['student_id']
        due_date = request.form['due_date']

        con = db()
        cur = con.cursor()

        cur.execute("SELECT quantity FROM books WHERE id=?", (book_id,))
        book = cur.fetchone()

        cur.execute("SELECT id FROM students WHERE id=?", (student_id,))
        student = cur.fetchone()

        cur.execute("""
        SELECT COUNT(*) FROM loans
        WHERE book_id=? AND return_date IS NULL
        """, (book_id,))
        active = cur.fetchone()[0]

        if not book:
            message = "Book not found."
        elif not student:
            message = "Student not found."
        elif active >= book['quantity']:
            message = "No available copies."
        elif due_date <= str(date.today()):
            message = "Due date must be in the future."
        else:
            cur.execute("""
            INSERT INTO loans(book_id,student_id,issue_date,due_date)
            VALUES(?,?,?,?)
            """, (
                book_id, student_id,
                str(date.today()), due_date
            ))
            con.commit()
            message = "Book issued successfully!"

        con.close()

    return layout("""
    <div class="panel">
        <h2>📕 Issue Book</h2>
        <form method="POST">
            <input type="number" name="book_id"
            placeholder="Book ID" required>

            <input type="number" name="student_id"
            placeholder="Student ID" required>

            <label>Due Date</label>
            <input type="date" name="due_date" required>

            <button>Issue Book</button>
        </form>
        <h3>""" + message + """</h3>
        <p>Check the Books and Students pages for their IDs.</p>
    </div>
    """)

# ISSUE HISTORY AND RETURN
@app.route('/history')
def history():
    if not login_required():
        return redirect('/login')

    con = db()
    cur = con.cursor()

    cur.execute("""
    SELECT l.id,b.title,s.name,l.issue_date,l.due_date,
    l.return_date,l.fine
    FROM loans l
    JOIN books b ON b.id=l.book_id
    JOIN students s ON s.id=l.student_id
    ORDER BY l.id DESC
    """)

    data = cur.fetchall()
    con.close()

    rows = ""
    for r in data:
        status = "Returned" if r['return_date'] else "Not Returned"

        action = (
            f'<a class="btn" href="/return/{r["id"]}">Return</a>'
            if not r['return_date'] else "Completed"
        )

        rows += f"""
        <tr>
            <td>{r['id']}</td>
            <td>{r['title']}</td>
            <td>{r['name']}</td>
            <td>{r['issue_date']}</td>
            <td>{r['due_date']}</td>
            <td>{status}</td>
            <td>₹{r['fine']}</td>
            <td>{action}</td>
        </tr>
        """

    return layout("""
    <div class="panel">
        <h2>📋 Book Issue History</h2>
        <table>
        <tr>
            <th>ID</th><th>Book</th><th>Student</th>
            <th>Issue Date</th><th>Due Date</th>
            <th>Status</th><th>Fine</th><th>Action</th>
        </tr>
    """ + rows + """
        </table>
    </div>
    """)

# RETURN BOOK AND LATE FINE
@app.route('/return/<int:id>')
def return_book(id):
    if not login_required():
        return redirect('/login')

    con = db()
    cur = con.cursor()

    cur.execute("""
    SELECT due_date FROM loans
    WHERE id=? AND return_date IS NULL
    """, (id,))

    loan = cur.fetchone()

    if loan:
        today = date.today()
        due = datetime.strptime(
            loan['due_date'], "%Y-%m-%d"
        ).date()

        late_days = max(0, (today - due).days)
        fine = late_days * 5

        cur.execute("""
        UPDATE loans
        SET return_date=?, fine=?
        WHERE id=?
        """, (str(today), fine, id))

    con.commit()
    con.close()

    return redirect('/history')

# FEEDBACK
@app.route('/feedback', methods=['GET','POST'])
def feedback():
    message = ""

    if request.method == 'POST':
        con = db()
        cur = con.cursor()

        cur.execute("""
        INSERT INTO feedback(name,message,rating)
        VALUES(?,?,?)
        """, (
            request.form['name'],
            request.form['message'],
            request.form['rating']
        ))

        con.commit()
        con.close()
        message = "Thank you for your feedback!"

    return layout("""
    <div class="panel">
        <h2>⭐ Student Feedback</h2>
        <form method="POST">
            <input name="name" placeholder="Your Name" required>

            <textarea name="message"
            placeholder="Write your feedback" required></textarea>

            <label>Rate Our Library</label>
            <select name="rating">
                <option value="5">⭐⭐⭐⭐⭐ Excellent</option>
                <option value="4">⭐⭐⭐⭐ Very Good</option>
                <option value="3">⭐⭐⭐ Good</option>
                <option value="2">⭐⭐ Average</option>
                <option value="1">⭐ Poor</option>
            </select>

            <button>Submit Feedback</button>
        </form>
        <h3>""" + message + """</h3>
    </div>
    """)

# ADMIN FEEDBACK VIEW
@app.route('/feedback-list')
def feedback_list():
    if not login_required():
        return redirect('/login')

    con = db()
    cur = con.cursor()
    cur.execute("SELECT * FROM feedback ORDER BY id DESC")
    data = cur.fetchall()
    con.close()

    rows = ""
    for f in data:
        rows += f"""
        <tr>
            <td>{f['name']}</td>
            <td>{f['message']}</td>
            <td>{f['rating']} / 5</td>
        </tr>
        """

    return layout("""
    <div class="panel">
        <h2>Student Feedback Records</h2>
        <table>
        <tr><th>Name</th><th>Feedback</th><th>Rating</th></tr>
    """ + rows + """
        </table>
    </div>
    """)

# CONTACT US
@app.route('/contact')
def contact():
    return layout("""
    <div class="panel">
        <h2>📞 Contact Us</h2>
        <h3>📧 Email</h3>
        <p>smartlibrary@gmail.com</p>
        <h3>📱 Phone</h3>
        <p>9876543210</p>
        <h3>📍 Address</h3>
        <p>Chennai, Tamil Nadu, India</p>
    </div>
    """)

# START SERVER
def run_app():
    app.run(host='0.0.0.0', port=5000, use_reloader=False)

Thread(target=run_app, daemon=True).start()

url = eval_js("google.colab.kernel.proxyPort(5000)")

display(HTML(f"""
<div style="background:#142b4d;padding:25px;border-radius:12px;">
<h2 style="color:white;">📚 SMART LIBRARY</h2>
<a href="{url}/" target="_blank"
style="background:#2875b8;color:white;padding:15px;
text-decoration:none;border-radius:8px;">
OPEN LIBRARY WEBSITE
</a>
</div>
"""))