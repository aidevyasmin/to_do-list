from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)
tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>To Do App</title>
    <style>
        body { font-family: Arial; background: #f4f6f8; padding: 40px; }
        h1 { color: #333; }
        input { padding: 8px; width: 220px; }
        button { padding: 8px 12px; margin-left: 5px; cursor: pointer; }
        li { background: white; margin: 8px 0; padding: 10px; border-radius: 5px;
             display: flex; justify-content: space-between; align-items: center; }
        .delete { background: red; color: white; border: none; }
        .edit { background: orange; color: white; border: none; }
    </style>
</head>
<body>
    <h1>📝 To Do List</h1>

    <form method="POST">
        <input type="text" name="task" placeholder="Enter task" required>
        <button type="submit">Add</button>
    </form>

    <ul>
        {% for task in tasks %}
            <li>
                {{ task }}
                <span>
                    <a href="/edit/{{ loop.index0 }}">
                        <button class="edit">Edit</button>
                    </a>
                    <a href="/delete/{{ loop.index0 }}">
                        <button class="delete">Delete</button>
                    </a>
                </span>
            </li>
        {% endfor %}
    </ul>
</body>
</html>
"""

EDIT_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Edit Task</title>
    <style>
        body { font-family: Arial; background: #f4f6f8; padding: 40px; }
        input { padding: 10px; width: 250px; }
        button { padding: 10px; }
    </style>
</head>
<body>
    <h2>Edit Task</h2>
    <form method="POST">
        <input type="text" name="task" value="{{ task }}" required>
        <button type="submit">Update</button>
    </form>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        task = request.form.get("task")
        tasks.append(task)
        return redirect(url_for("home"))
    return render_template_string(HTML, tasks=tasks)

@app.route("/delete/<int:index>")
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for("home"))

@app.route("/edit/<int:index>", methods=["GET", "POST"])
def edit(index):
    if request.method == "POST":
        new_task = request.form.get("task")
        tasks[index] = new_task
        return redirect(url_for("home"))
    return render_template_string(EDIT_HTML, task=tasks[index])

if __name__ == "__main__":
    app.run(debug=True)
