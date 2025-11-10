from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Task
from forms import TaskForm


def create_app(db_uri="sqlite:///tasks.db"):
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = db_uri
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['SECRET_KEY'] = 'dev-secret-key'
    app.config['WTF_CSRF_ENABLED'] = False

    db.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route('/')
    def index():
        tasks = Task.query.order_by(Task.id.desc()).all()
        return render_template('index.html', tasks=tasks)

    @app.route('/create', methods=['GET', 'POST'])
    def create():
        form = TaskForm()
        if request.method == 'POST':
            t = Task(
                title=form.title.data,
                description=form.description.data,
                status='todo',
                priority=form.priority.data
            )
            db.session.add(t)
            db.session.commit()
            flash('Tarefa criada!', 'success')
            return redirect(url_for('index'))
        return render_template('create.html', form=form)

    @app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
    def edit(task_id):
        task = Task.query.get_or_404(task_id)
        form = TaskForm(obj=task)
        if request.method == 'POST':
            task.title = form.title.data
            task.description = form.description.data
            task.priority = form.priority.data
            task.status = form.status.data
            db.session.commit()
            flash('Tarefa atualizada!', 'success')
            return redirect(url_for('index'))
        return render_template('edit.html', form=form, task=task)

    @app.route('/delete/<int:task_id>', methods=['POST'])
    def delete(task_id):
        task = Task.query.get_or_404(task_id)
        db.session.delete(task)
        db.session.commit()
        flash('Tarefa removida', 'info')
        return redirect(url_for('index'))

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
