from flask import Flask, render_template, request, redirect, url_for
from models import db, Todo

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///todo.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def index():
    todos = Todo.query.order_by(Todo.due_date, Todo.due_time).all()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def add():
    title = request.form['title']
    description = request.form['description']
    due_date = request.form['due_date']
    due_time = request.form['due_time']

    new_todo = Todo(
        title=title,
        description=description,
        due_date=due_date,
        due_time=due_time
    )
    db.session.add(new_todo)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/done/<int:todo_id>')
def mark_done(todo_id):
    todo = Todo.query.get(todo_id)
    if todo:
        todo.done = True
        db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)

