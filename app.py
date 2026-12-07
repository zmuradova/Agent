from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

students = []
next_id = 0  # Initialize next_id to 0

@app.route('/')
def index():
    return render_template_string('''
        <!DOCTYPE html>
        <html>
        <head>
            <title>Student Records</title>
        </head>
        <body>
            <h1>Student Records</h1>
            <form method="post">
                <label for="name">Name:</label>
                <input type="text" id="name" name="name"><br><br>
                <label for="grade">Grade:</label>
                <input type="number" id="grade" name="grade"><br><br>
                <input type="submit" value="Add Student">
            </form>
            <table border="1">
                <tr>
                    <th>ID</th>
                    <th>Name</th>
                    <th>Grade</th>
                    <th>Delete</th>
                </tr>
                {% for student in students %}
                <tr>
                    <td>{{ student['id'] }}</td>
                    <td>{{ student['name'] }}</td>
                    <td>{{ student['grade'] }}</td>
                    <td><form method="post" action="/delete/{{ student['id'] }}">
                        <input type="hidden" name="id" value="{{ student['id'] }}">
                        <button type="submit">Delete</button>
                    </form></td>
                </tr>
                {% endfor %}
            </table>
        </body>
        </html>
    ''', students=students)

@app.route('/', methods=['POST'])
def add_student():
    global next_id
    try:
        name = request.form['name']
        grade = int(request.form['grade'])
        if not name or not isinstance(grade, int) or grade < 0 or grade > 100:
            raise ValueError("Invalid input. Please enter a non-empty name and a grade between 0 and 100.")
        next_id += 1
        students.append({'id': next_id, 'name': name, 'grade': grade})
        return redirect('/')
    except ValueError as e:
        return render_template_string('''
            <!DOCTYPE html>
            <html>
            <head>
                <title>Error</title>
            </head>
            <body>
                <h1>Error</h1>
                <p>{{ e }}</p>
            </body>
            </html>
        ''', e=e)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_student(id):
    global students
    students = [student for student in students if student['id'] != id]
    return redirect('/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
