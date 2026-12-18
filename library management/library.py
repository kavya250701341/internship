!pip install flask

from flask import Flask, request, redirect, session
from IPython.display import display, HTML
from google.colab.output import eval_js
from threading import Thread
from datetime import date, datetime
from werkzeug.security import generate_password_hash, check_password_hash
from markupsafe import escape
import sqlite3
import json

app = Flask(__name__)
app.secret_key = "smart_library_secret_2026"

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
        title TEXT, author TEXT, category TEXT,
        year TEXT, quantity INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT, department TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, email TEXT UNIQUE, password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS loans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id INTEGER, student_id INTEGER,
        user_id INTEGER, issue_date TEXT,
        due_date TEXT, return_date TEXT,
        fine INTEGER DEFAULT 0
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS feedback(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, message TEXT, rating INTEGER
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
            ("Rich Dad Poor Dad","Robert Kiyosaki","Finance","1997",4),
            ("Atomic Habits","James Clear","Education","2018",5),
            ("The Power of Your Subconscious Mind","Joseph Murphy","Education","1963",3),
            ("A Brief History of Time","Stephen Hawking","Science","1988",4),
            ("The Secret","Rhonda Byrne","Education","2006",3),
            ("Think Like a Monk","Jay Shetty","Biography","2020",4)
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

# BOOK IMAGES

book_images = {
    "Fiction": "https://images.unsplash.com/photo-1543002588-bfa74002ed7e",
    "Biography": "https://images.unsplash.com/photo-1544947950-fa07a98d237f",
    "Technology": "https://images.unsplash.com/photo-1512820790803-83ca734da794",
    "Fantasy": "https://images.unsplash.com/photo-1519682337058-a94d519337bc",
    "Finance": "https://images.unsplash.com/photo-1554224155-6726b3ff858f",
    "Education": "https://images.unsplash.com/photo-1532012197267-da84d127e765",
    "Science": "https://images.unsplash.com/photo-1532094349884-543bc11b234d",
    "History": "https://images.unsplash.com/photo-1461360370896-922624d12aa1"
}

default_image = "https://images.unsplash.com/photo-1507842217343-583bb7270b66"

# CSS DESIGN

style = """
<style>
* {box-sizing:border-box;}

body {
    margin:0;
    font-family:Arial,sans-serif;
    background:#edf2f8;
    color:#25334a;
}

header {
    background:#142b4d;
    color:white;
    padding:22px;
    text-align:center;
}

header h1 {margin:5px;letter-spacing:2px;}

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

.container {width:92%;margin:30px auto;}

.hero {
    background:
    linear-gradient(rgba(10,25,50,.65),rgba(10,25,50,.65)),
    url('https://images.unsplash.com/photo-1507842217343-583bb7270b66');
    background-size:cover;
    background-position:center;
    padding:85px 35px;
    color:white;
    border-radius:15px;
    margin-bottom:30px;
}

.hero h1 {font-size:36px;}
.hero p {font-size:17px;}

.cards {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(190px,1fr));
    gap:20px;
    margin:25px 0;
}

.card {
    background:white;
    padding:18px;
    border-radius:12px;
    box-shadow:0 3px 12px #0002;
    text-align:center;
}

.card img {
    width:100%;
    height:180px;
    object-fit:cover;
    border-radius:8px;
}

.card h1 {color:#356bb0;}

.panel {
    background:white;
    padding:25px;
    border-radius:12px;
    margin:22px 0;
    box-shadow:0 3px 12px #0002;
}

input,select,textarea {
    width:100%;
    padding:13px;
    margin:10px 0;
    border:1px solid #ccd5e1;
    border-radius:6px;
    font-size:14px;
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
    margin:4px;
}

button:hover,.btn:hover {background:#142b4d;}

.book-grid {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(210px,1fr));
    gap:22px;
    margin-top:25px;
}

.book-card {
    background:white;
    padding:15px;
    border-radius:12px;
    box-shadow:0 3px 12px #0002;
    text-align:center;
    transition:transform .2s;
}

.book-card:hover {transform:translateY(-5px);}

.book-card img {
    width:100%;
    height:220px;
    object-fit:cover;
    border-radius:8px;
}

.book-card h3 {color:#285b99;}
.book-card p {color:#555;font-size:14px;}

.book-card .category {
    background:#e5f1ff;
    color:#285b99;
    padding:6px;
    border-radius:15px;
    display:inline-block;
}

table {
    width:100%;
    border-collapse:collapse;
    background:white;
    margin-top:15px;
}

th,td {
    padding:12px;
    text-align:center;
    border-bottom:1px solid #ddd;
}

th {background:#203e68;color:white;}

footer {
    background:#142b4d;
    color:white;
    padding:22px;
    text-align:center;
    margin-top:40px;
}

.section-title {color:#203e68;margin-top:35px;}

.info {
    background:#e0f7f4;
    padding:12px;
    border-radius:8px;
    margin:15px 0;
}

.login-card {border-top:5px solid #285b99;}

.chart-grid {
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(280px,1fr));
    gap:22px;
    margin:25px 0;
}

.chart-box {
    background:white;
    padding:22px;
    border-radius:12px;
    box-shadow:0 3px 12px #0002;
    min-width:0;
}

.chart-box h3 {
    color:#203e68;
    text-align:center;
}

.chart-box canvas {
    width:100% !important;
    max-height:310px;
}

.stat-number {
    font-size:34px;
    font-weight:bold;
    color:#285b99;
}

@media(max-width:650px) {
    .container {width:96%;}
    .hero {padding:45px 20px;}
    .hero h1 {font-size:27px;}
    nav a {margin:6px;}
    table {font-size:11px;}
    th,td {padding:6px;}
    .book-card img {height:190px;}
}
</style>
"""

# COMMON LAYOUT

def layout(content):

    nav = """
    <nav>
    <a href="/">Home</a>
    <a href="/books">Books</a>
    <a href="/contact">Contact Us</a>
    <a href="/feedback">Feedback</a>
    """

    if session.get("admin"):
        nav += """
        <a href="/dashboard">Dashboard</a>
        <a href="/add">Add Book</a>
        <a href="/students">Students</a>
        <a href="/issue">Issue Book</a>
        <a href="/history">History</a>
        <a href="/feedback-list">Feedback Records</a>
        <a href="/logout">Logout</a>
        """
    elif session.get("user_id"):
        nav += """
        <a href="/user-dashboard">My Dashboard</a>
        <a href="/user-logout">Logout</a>
        """
    else:
        nav += """
        <a href="/user-login">User Login</a>
        <a href="/register">Register</a>
        <a href="/login">Admin Login</a>
        """

    nav += "</nav>"

    return style + """
    <header>
        <h1>📚 SMART LIBRARY</h1>
        <p>Advanced Library Management System</p>
    </header>
    """ + nav + """
    <div class="container">
    """ + content + """
    </div>
    <footer>
        <h3>📚 SMART LIBRARY</h3>
        <p>Knowledge is Power | Read Every Day</p>
        <p>© 2026 Library Management System</p>
    </footer>
    """

def admin_required():
    return session.get("admin") == True

# HOME PAGE

@app.route('/')
def home():
    return layout("""
    <div class="hero">
        <h1>Welcome to Smart Library 📚</h1>
        <h3>Your Gateway to Knowledge</h3>
        <p>Discover new books, explore knowledge and enjoy reading.</p>
        <a class="btn" href="/books">Explore Books</a>
    </div>

    <h2 class="section-title" style="text-align:center;">Choose Your Login</h2>

    <div class="cards">
        <div class="card login-card">
            <img src="https://images.unsplash.com/photo-1507842217343-583bb7270b66">
            <h2>🔐 Admin Login</h2>
            <p>Manage books, students, issue records and library activities.</p>
            <a class="btn" href="/login">Admin Login</a>
        </div>

        <div class="card login-card">
            <img src="https://images.unsplash.com/photo-1495446815901-a7297e633e8d">
            <h2>👤 User Login</h2>
            <p>Login to your account and explore our library collection.</p>
            <a class="btn" href="/user-login">User Login</a>
            <br><br>
            <a href="/register">New User? Register Here</a>
        </div>
    </div>

    <h2 class="section-title">📖 Popular Categories</h2>
    <div class="cards">
        <div class="card">
            <img src="https://images.unsplash.com/photo-1543002588-bfa74002ed7e">
            <h3>Fiction Books</h3><p>Explore exciting stories.</p>
        </div>
        <div class="card">
            <img src="https://images.unsplash.com/photo-1532012197267-da84d127e765">
            <h3>Education</h3><p>Learn something new every day.</p>
        </div>
        <div class="card">
            <img src="https://images.unsplash.com/photo-1532094349884-543bc11b234d">
            <h3>Science</h3><p>Discover the world of science.</p>
        </div>
        <div class="card">
            <img src="https://images.unsplash.com/photo-1512820790803-83ca734da794">
            <h3>Technology</h3><p>Explore modern technology.</p>
        </div>
    </div>

    <h2 class="section-title">🌟 Explore Our Library</h2>
    <div class="cards">
        <div class="card">
            <img src="https://images.unsplash.com/photo-1495446815901-a7297e633e8d">
            <h3>Book Collection</h3><p>Discover different books and authors.</p>
        </div>
        <div class="card">
            <img src="https://images.unsplash.com/photo-1456513080510-7bf3a84b82f8">
            <h3>Study Area</h3><p>A peaceful place to learn.</p>
        </div>
        <div class="card">
            <img src="https://images.unsplash.com/photo-1507842217343-583bb7270b66">
            <h3>Reading Space</h3><p>Enjoy your favourite books.</p>
        </div>
    </div>

    <div class="panel">
        <h2>Why Choose Smart Library?</h2>
        <p>✔ Separate Admin and User Login</p>
        <p>✔ Online User Registration</p>
        <p>✔ Book Management</p>
        <p>✔ Student Feedback</p>
        <p>✔ Admin Dashboard</p>
        <p>✔ Book Issue and Return Management</p>
    </div>
    """)

# ADMIN LOGIN

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        if (request.form['username'] == 'admin'
        and request.form['password'] == '1234'):
            session.clear()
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
            <input name="password" type="password" placeholder="Password" required>
            <button>Login</button>
        </form>
    </div>
    """)

# USER REGISTRATION

@app.route('/register', methods=['GET','POST'])
def register():
    message = ""

    if request.method == 'POST':
        con = db()
        cur = con.cursor()

        try:
            cur.execute("""
            INSERT INTO users(name,email,password)
            VALUES(?,?,?)
            """, (
                request.form['name'],
                request.form['email'],
                generate_password_hash(request.form['password'])
            ))
            con.commit()
            message = "Registration successful! Please login."
        except sqlite3.IntegrityError:
            message = "Email already registered!"
        con.close()

    return layout("""
    <div class="panel">
        <h2>📝 Create User Account</h2>
        <form method="POST">
            <input name="name" placeholder="Full Name" required>
            <input name="email" type="email" placeholder="Email Address" required>
            <input name="password" type="password" minlength="6" placeholder="Create Password" required>
            <button>Register</button>
        </form>
        <h3>""" + message + """</h3>
        <p>Already registered? <a href="/user-login">Login Here</a></p>
    </div>
    """)

# USER LOGIN

@app.route('/user-login', methods=['GET','POST'])
def user_login():
    message = ""

    if request.method == 'POST':
        con = db()
        cur = con.cursor()
        cur.execute("SELECT * FROM users WHERE email=?", (request.form['email'],))
        user = cur.fetchone()
        con.close()

        if user and check_password_hash(user['password'],request.form['password']):
            session.clear()
            session['user_id'] = user['id']
            session['user_name'] = user['name']
            return redirect('/user-dashboard')

        message = "Invalid email or password!"

    return layout("""
    <div class="panel">
        <h2>🔐 User Login</h2>
        <form method="POST">
            <input name="email" type="email" placeholder="Enter Email" required>
            <input name="password" type="password" placeholder="Enter Password" required>
            <button>Login</button>
        </form>
        <h3>""" + message + """</h3>
        <p>New user? <a href="/register">Create Account</a></p>
    </div>
    """)

# USER DASHBOARD

@app.route('/user-dashboard')
def user_dashboard():
    if not session.get('user_id'):
        return redirect('/user-login')

    con = db()
    cur = con.cursor()
    cur.execute("SELECT COUNT(*) FROM books")
    total = cur.fetchone()[0]
    cur.execute("""
    SELECT COUNT(*) FROM loans
    WHERE user_id=? AND return_date IS NULL
    """, (session['user_id'],))
    issued = cur.fetchone()[0]
    con.close()

    return layout(f"""
    <div class="hero">
        <h1>Welcome, {escape(session['user_name'])}! 📚</h1>
        <h3>Your Personal Library Dashboard</h3>
        <p>Explore books and enjoy reading.</p>
        <a class="btn" href="/books">Explore Books</a>
    </div>
    <div class="cards">
        <div class="card"><h2>📚 Total Books</h2><h1>{total}</h1></div>
        <div class="card"><h2>📕 My Issued Books</h2><h1>{issued}</h1></div>
    </div>
    <div class="panel">
        <h2>Library Services</h2>
        <a class="btn" href="/books">Browse Books</a>
        <a class="btn" href="/feedback">Give Feedback</a>
        <a class="btn" href="/contact">Contact Us</a>
    </div>
    """)

# ADMIN DASHBOARD WITH GRAPHS

@app.route('/dashboard')
def dashboard():
    if not admin_required():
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
    students_count = cur.fetchone()[0]

    # CATEGORY GRAPH
    cur.execute("""
    SELECT category, COUNT(*) AS total
    FROM books GROUP BY category
    """)
    categories = cur.fetchall()

    category_labels = [r['category'] for r in categories]
    category_values = [r['total'] for r in categories]

    # AVAILABILITY GRAPH
    available = max(0, copies - issued)

    # MONTHLY ISSUE GRAPH
    cur.execute("""
    SELECT strftime('%m',issue_date) AS month,
           COUNT(*) AS total
    FROM loans
    WHERE strftime('%Y',issue_date)=?
    GROUP BY month
    ORDER BY month
    """, (str(date.today().year),))

    monthly = cur.fetchall()

    month_names = [
        "Jan","Feb","Mar","Apr","May","Jun",
        "Jul","Aug","Sep","Oct","Nov","Dec"
    ]

    monthly_values = [0] * 12

    for r in monthly:
        if r['month']:
            monthly_values[int(r['month'])-1] = r['total']

    # FEEDBACK GRAPH
    cur.execute("""
    SELECT rating,COUNT(*) AS total
    FROM feedback GROUP BY rating ORDER BY rating
    """)
    ratings = cur.fetchall()

    rating_values = [0] * 5
    for r in ratings:
        rating_values[int(r['rating'])-1] = r['total']

    con.close()

    category_json = json.dumps(category_labels)
    category_data = json.dumps(category_values)
    monthly_json = json.dumps(monthly_values)
    rating_json = json.dumps(rating_values)

    return layout(f"""
    <div class="hero">
        <h1>Admin Dashboard 📊</h1>
        <p>Manage your library activities in one place.</p>
        <a class="btn" href="/add">Add New Book</a>
    </div>

    <h2 class="section-title">📈 Library Statistics</h2>

    <div class="cards">
        <div class="card">
            <h3>📚 Book Titles</h3>
            <div class="stat-number">{total}</div>
        </div>

        <div class="card">
            <h3>📖 Total Copies</h3>
            <div class="stat-number">{copies}</div>
        </div>

        <div class="card">
            <h3>📕 Issued Books</h3>
            <div class="stat-number">{issued}</div>
        </div>

        <div class="card">
            <h3>🎓 Students</h3>
            <div class="stat-number">{students_count}</div>
        </div>

        <div class="card">
            <h3>⏰ Overdue Books</h3>
            <div class="stat-number">{overdue}</div>
        </div>
    </div>

    <h2 class="section-title">📊 Library Analytics</h2>

    <div class="chart-grid">

        <div class="chart-box">
            <h3>📚 Books by Category</h3>
            <canvas id="categoryChart"></canvas>
        </div>

        <div class="chart-box">
            <h3>📖 Book Availability</h3>
            <canvas id="availabilityChart"></canvas>
        </div>

        <div class="chart-box">
            <h3>📅 Monthly Book Issues</h3>
            <canvas id="monthlyChart"></canvas>
        </div>

        <div class="chart-box">
            <h3>⭐ Student Feedback Ratings</h3>
            <canvas id="ratingChart"></canvas>
        </div>

    </div>

    <div class="panel">
        <h2>Quick Actions</h2>
        <a class="btn" href="/add">Add Book</a>
        <a class="btn" href="/students">Students</a>
        <a class="btn" href="/issue">Issue Book</a>
        <a class="btn" href="/history">History</a>
        <a class="btn" href="/feedback-list">Feedback Records</a>
    </div>

    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>

    <script>
    const categoryLabels = {category_json};
    const categoryData = {category_data};
    const monthlyData = {monthly_json};
    const ratingData = {rating_json};

    new Chart(document.getElementById('categoryChart'), {{
        type: 'doughnut',
        data: {{
            labels: categoryLabels,
            datasets: [{{
                data: categoryData,
                backgroundColor: [
                    '#285b99','#61c0bf','#f6bd60',
                    '#f28482','#9b8ac4','#5c9ead',
                    '#f4a261','#8ab17d'
                ],
                borderWidth: 2
            }}]
        }},
        options: {{
            responsive:true,
            plugins: {{
                legend: {{position:'bottom'}}
            }}
        }}
    }});

    new Chart(document.getElementById('availabilityChart'), {{
        type:'pie',
        data:{{
            labels:['Available Copies','Issued Books'],
            datasets:[{{
                data:[{available},{issued}],
                backgroundColor:['#61c0bf','#f28482']
            }}]
        }},
        options:{{
            responsive:true,
            plugins:{{legend:{{position:'bottom'}}}}
        }}
    }});

    new Chart(document.getElementById('monthlyChart'), {{
        type:'bar',
        data:{{
            labels:['Jan','Feb','Mar','Apr','May','Jun',
                    'Jul','Aug','Sep','Oct','Nov','Dec'],
            datasets:[{{
                label:'Books Issued',
                data:monthlyData,
                backgroundColor:'#4386c6',
                borderRadius:6
            }}]
        }},
        options:{{
            responsive:true,
            scales:{{y:{{beginAtZero:true,ticks:{{precision:0}}}}}}
        }}
    }});

    new Chart(document.getElementById('ratingChart'), {{
        type:'bar',
        data:{{
            labels:['1 Star','2 Stars','3 Stars','4 Stars','5 Stars'],
            datasets:[{{
                label:'Number of Reviews',
                data:ratingData,
                backgroundColor:[
                    '#f28482','#f6bd60','#9b8ac4',
                    '#61c0bf','#4386c6'
                ],
                borderRadius:6
            }}]
        }},
        options:{{
            responsive:true,
            scales:{{y:{{beginAtZero:true,ticks:{{precision:0}}}}}}
        }}
    }});
    </script>
    """)

# ADD BOOK

@app.route('/add', methods=['GET','POST'])
def add():
    if not admin_required():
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
            int(request.form['quantity'])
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
                <option>Fantasy</option>
                <option>Finance</option>
            </select>
            <input name="year" placeholder="Published Year" required>
            <input name="quantity" type="number" min="1" placeholder="Number of Copies" required>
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
        img = book_images.get(b['category'], default_image)
        rows += f"""
        <div class="book-card">
            <img src="{img}" alt="Book image">
            <h3>{escape(b['title'])}</h3>
            <p>Author: {escape(b['author'])}</p>
            <p class="category">{escape(b['category'])}</p>
            <p>Published Year: {escape(b['year'])}</p>
            <p><b>Available Copies: {b['available']}</b></p>
        </div>
        """

    return layout("""
    <div class="panel">
        <h2>📚 Book Collection</h2>
        <form method="GET">
            <input name="search" placeholder="Search books or authors"
            value=\"""" + str(escape(keyword)) + """\">
            <select name="category">
                <option value="">All Categories</option>
                <option>Science</option>
                <option>Technology</option>
                <option>Fiction</option>
                <option>History</option>
                <option>Biography</option>
                <option>Education</option>
                <option>Fantasy</option>
                <option>Finance</option>
            </select>
            <button>🔍 Search Books</button>
        </form>
    </div>
    <h2 class="section-title">Available Books</h2>
    <div class="book-grid">
    """ + rows + """
    </div>
    """)

# STUDENT MANAGEMENT

@app.route('/students', methods=['GET','POST'])
def students():
    if not admin_required():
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
            <td>{escape(s['name'])}</td>
            <td>{escape(s['email'])}</td>
            <td>{escape(s['department'])}</td>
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
    if not admin_required():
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
            """, (book_id,student_id,str(date.today()),due_date))
            con.commit()
            message = "Book issued successfully!"

        con.close()

    return layout("""
    <div class="panel">
        <h2>📕 Issue Book</h2>
        <form method="POST">
            <input type="number" name="book_id" placeholder="Book ID" required>
            <input type="number" name="student_id" placeholder="Student ID" required>
            <label>Due Date</label>
            <input type="date" name="due_date" required>
            <button>Issue Book</button>
        </form>
        <div class="info">
            <h3>""" + message + """</h3>
            <p>Check the Books and Students pages for their IDs.</p>
        </div>
    </div>
    """)

# ISSUE HISTORY

@app.route('/history')
def history():
    if not admin_required():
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
            <td>{escape(r['title'])}</td>
            <td>{escape(r['name'])}</td>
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

# RETURN BOOK

@app.route('/return/<int:id>')
def return_book(id):
    if not admin_required():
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
        due = datetime.strptime(loan['due_date'],"%Y-%m-%d").date()
        late_days = max(0,(today-due).days)
        fine = late_days * 5

        cur.execute("""
        UPDATE loans SET return_date=?,fine=? WHERE id=?
        """, (str(today),fine,id))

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
            int(request.form['rating'])
        ))
        con.commit()
        con.close()
        message = "Thank you for your feedback!"

    return layout("""
    <div class="panel">
        <h2>⭐ Student Feedback</h2>
        <form method="POST">
            <input name="name" placeholder="Your Name" required>
            <textarea name="message" placeholder="Write your feedback" required></textarea>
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
        <div class="info"><h3>""" + message + """</h3></div>
    </div>
    """)

# ADMIN FEEDBACK VIEW

@app.route('/feedback-list')
def feedback_list():
    if not admin_required():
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
            <td>{escape(f['name'])}</td>
            <td>{escape(f['message'])}</td>
            <td>{f['rating']} / 5</td>
        </tr>
        """

    return layout("""
    <div class="panel">
        <h2>⭐ Student Feedback Records</h2>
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
    <div class="hero">
        <h1>Contact Our Library 📞</h1>
        <p>We are always happy to help our readers.</p>
    </div>
    <div class="cards">
        <div class="card">
            <h1>📧</h1><h3>Email</h3>
            <p>smartlibrary@gmail.com</p>
        </div>
        <div class="card">
            <h1>📱</h1><h3>Phone</h3>
            <p>9876543210</p>
        </div>
        <div class="card">
            <h1>📍</h1><h3>Address</h3>
            <p>Chennai, Tamil Nadu, India</p>
        </div>
    </div>
    <div class="panel">
        <h2>Our Library</h2>
        <img src="https://images.unsplash.com/photo-1507842217343-583bb7270b66"
        style="width:100%;height:300px;object-fit:cover;border-radius:10px;">
        <p>Visit our library and discover a world of knowledge.</p>
    </div>
    """)

# LOGOUT

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/user-logout')
def user_logout():
    session.clear()
    return redirect('/')

# START SERVER

def run_app():
    app.run(host='0.0.0.0',port=5000,use_reloader=False)

Thread(target=run_app, daemon=True).start()

url = eval_js("google.colab.kernel.proxyPort(5000)")

display(HTML(f"""
<div style="background:#142b4d;padding:25px;
border-radius:12px;text-align:center;">
<h2 style="color:white;">📚 SMART LIBRARY</h2>
<p style="color:white;">Your Digital Library Management System</p>
<a href="{url}/" target="_blank"
style="background:#2875b8;color:white;padding:15px;
text-decoration:none;border-radius:8px;display:inline-block;">
OPEN LIBRARY WEBSITE
</a>
</div>
"""))