from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)

# In-memory task list (each task is a dictionary)
tasks = []

@app.route('/')
def index():
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['POST'])
def add():
    task_name = request.form.get('task')
    due_date = request.form.get('due_date')
    priority = request.form.get('priority')
    if task_name:
        task = {
            "name": task_name,
            "completed": False,
            "due_date": due_date,
            "priority": priority
        }
        tasks.append(task)
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete(task_id):
    if 0 <= task_id < len(tasks):
        tasks.pop(task_id)
    return redirect(url_for('index'))

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
def edit(task_id):
    if 0 <= task_id < len(tasks):
        if request.method == 'POST':
            task_name = request.form.get('task')
            due_date = request.form.get('due_date')
            priority = request.form.get('priority')
            if task_name:
                tasks[task_id]["name"] = task_name
                tasks[task_id]["due_date"] = due_date
                tasks[task_id]["priority"] = priority
            return redirect(url_for('index'))
        return render_template('edit.html', task_id=task_id, task=tasks[task_id])
    return redirect(url_for('index'))

@app.route('/toggle/<int:task_id>')
def toggle(task_id):
    if 0 <= task_id < len(tasks):
        tasks[task_id]["completed"] = not tasks[task_id]["completed"]
    return redirect(url_for('index'))

# Optional: API endpoint for drag-and-drop reorderingg
@app.route('/reorder', methods=['POST'])
def reorder():
    order = request.json.get("order")  # list of indicess
    global tasks
    tasks = [tasks[i] for i in order]
    return jsonify({"status": "success"})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)

