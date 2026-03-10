from flask import Flask, request, redirect, url_for, render_template_string
import mysql.connector
from config import DB_CONFIG

app = Flask(__name__)

def get_connection():
    return mysql.connector.connect(**DB_CONFIG)

# ---------------- HOME ----------------

home_page = """
<h1>College Management System</h1>

<ul>
<li><a href="/students">Student Management</a></li>
<li><a href="/teachers">Teacher Management</a></li>
<li><a href="/courses">Course Management</a></li>
</ul>
"""

@app.route("/")
def home():
    return render_template_string(home_page)

# ---------------- STUDENTS ----------------

students_page = """
<h2>Students</h2>

<form method="post" action="/add_student">
Name <input name="name"><br><br>
Email <input name="email"><br><br>
Course <input name="course"><br><br>
<button>Add Student</button>
</form>

<br>

<table border="1">
<tr>
<th>ID</th>
<th>Name</th>
<th>Email</th>
<th>Course</th>
<th>Action</th>
</tr>

{% for s in students %}
<tr>
<td>{{s.id}}</td>
<td>{{s.name}}</td>
<td>{{s.email}}</td>
<td>{{s.course}}</td>
<td><a href="/delete_student/{{s.id}}">Delete</a></td>
</tr>
{% endfor %}

</table>

<br>
<a href="/">Back</a>
"""

@app.route("/students")
def students():

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM students")
    data = cur.fetchall()

    conn.close()

    return render_template_string(students_page, students=data)

@app.route("/add_student", methods=["POST"])
def add_student():

    name = request.form["name"]
    email = request.form["email"]
    course = request.form["course"]

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO students(name,email,course) VALUES(%s,%s,%s)",
        (name,email,course)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("students"))

@app.route("/delete_student/<int:id>")
def delete_student(id):

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("DELETE FROM students WHERE id=%s",(id,))

    conn.commit()
    conn.close()

    return redirect(url_for("students"))

# ---------------- TEACHERS ----------------

teachers_page = """
<h2>Teachers</h2>

<form method="post" action="/add_teacher">

Name <input name="name"><br><br>
Subject <input name="subject"><br><br>

<button>Add Teacher</button>

</form>

<br>

<table border="1">

<tr>
<th>ID</th>
<th>Name</th>
<th>Subject</th>
</tr>

{% for t in teachers %}

<tr>
<td>{{t.id}}</td>
<td>{{t.name}}</td>
<td>{{t.subject}}</td>
</tr>

{% endfor %}

</table>

<br>

<a href="/">Back</a>
"""

@app.route("/teachers")
def teachers():

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM teachers")
    data = cur.fetchall()

    conn.close()

    return render_template_string(teachers_page, teachers=data)

@app.route("/add_teacher", methods=["POST"])
def add_teacher():

    name = request.form["name"]
    subject = request.form["subject"]

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO teachers(name,subject) VALUES(%s,%s)",
        (name,subject)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("teachers"))

# ---------------- COURSES ----------------

courses_page = """
<h2>Courses</h2>

<form method="post" action="/add_course">

Course Name <input name="name">

<button>Add Course</button>

</form>

<br>

<table border="1">

<tr>
<th>ID</th>
<th>Name</th>
</tr>

{% for c in courses %}

<tr>
<td>{{c.id}}</td>
<td>{{c.name}}</td>
</tr>

{% endfor %}

</table>

<br>

<a href="/">Back</a>
"""

@app.route("/courses")
def courses():

    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM courses")
    data = cur.fetchall()

    conn.close()

    return render_template_string(courses_page, courses=data)

@app.route("/add_course", methods=["POST"])
def add_course():

    name = request.form["name"]

    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO courses(name) VALUES(%s)",
        (name,)
    )

    conn.commit()
    conn.close()

    return redirect(url_for("courses"))

# ---------------- RUN SERVER ----------------

if __name__ == "__main__":
    app.run(debug=True)