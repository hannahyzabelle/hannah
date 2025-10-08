from flask import Flask, render_template_string, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Student model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    course = db.Column(db.String(100), nullable=False)
    year = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f'<Student {self.name}>'

# Create the database
with app.app_context():
    db.create_all()

# HTML Templates with embedded CSS
index_html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Student Database</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f9f5ff;
            color: #3b006a;
            margin: 40px;
        }
        h1 {
            color: #5a189a;
            text-align: center;
        }
        a {
            color: white;
            background-color: #7b2cbf;
            padding: 8px 15px;
            text-decoration: none;
            border-radius: 8px;
            font-size: 14px;
        }
        a:hover {
            background-color: #9d4edd;
        }
        table {
            width: 80%;
            margin: 30px auto;
            border-collapse: collapse;
            box-shadow: 0 0 10px rgba(91, 0, 175, 0.3);
            background-color: white;
        }
        th, td {
            border: 1px solid #d3bdf0;
            padding: 10px;
            text-align: center;
        }
        th {
            background-color: #7b2cbf;
            color: white;
        }
        button {
            background-color: #9d4edd;
            color: white;
            border: none;
            padding: 8px 14px;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover {
            background-color: #c77dff;
        }
        .center {
            text-align: center;
        }
    </style>
</head>
<body>
    <h1>Student List</h1>
    <div class="center">
        <a href="/add">Add Student</a>
    </div>

    <table>
        <tr>
            <th>ID</th>
            <th>Name</th>
            <th>Course</th>
            <th>Year</th>
            <th>Action</th>
        </tr>
        {% for student in students %}
        <tr>
            <td>{{ student.id }}</td>
            <td>{{ student.name }}</td>
            <td>{{ student.course }}</td>
            <td>{{ student.year }}</td>
            <td><a href="/delete/{{ student.id }}">Delete</a></td>
        </tr>
        {% endfor %}
    </table>
</body>
</html>
"""

add_html = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Add Student</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f9f5ff;
            color: #3b006a;
            margin: 40px;
            text-align: center;
        }
        h1 {
            color: #5a189a;
        }
        input {
            padding: 10px;
            margin: 8px;
            width: 250px;
            border: 1px solid #cdb4db;
            border-radius: 6px;
        }
        button {
            background-color: #7b2cbf;
            color: white;
            border: none;
            padding: 10px 16px;
            border-radius: 6px;
            cursor: pointer;
        }
        button:hover {
            background-color: #9d4edd;
        }
        a {
            color: white;
            background-color: #7b2cbf;
            padding: 8px 15px;
            text-decoration: none;
            border-radius: 8px;
            font-size: 14px;
        }
        a:hover {
            background-color: #9d4edd;
        }
    </style>
</head>
<body>
    <h1>Add New Student</h1>
    <form method="POST">
        <p><input type="text" name="name" placeholder="Student Name" required></p>
        <p><input type="text" name="course" placeholder="Course" required></p>
        <p><input type="text" name="year" placeholder="Year" required></p>
        <p><button type="submit">Add Student</button></p>
    </form>
    <a href="/">Back</a>
</body>
</html>
"""

# Routes
@app.route('/')
def index():
    students = Student.query.all()
    return render_template_string(index_html, students=students)

@app.route('/add', methods=['GET', 'POST'])
def add_student():
    if request.method == 'POST':
        name = request.form['name']
        course = request.form['course']
        year = request.form['year']
        new_student = Student(name=name, course=course, year=year)
        db.session.add(new_student)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template_string(add_html)

@app.route('/delete/<int:id>')
def delete_student(id):
    student = Student.query.get(id)
    db.session.delete(student)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
