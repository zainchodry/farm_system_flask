from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extenshions import db
from app.models import Livestock, Task, User
from app.forms import LivestockForm, TaskForm

farm = Blueprint('farm', __name__)

@farm.route('/livestock', methods=['GET', 'POST'])
@login_required
def livestock():
    form = LivestockForm()
    if form.validate_on_submit():
        animal = Livestock(tag_id=form.tag_id.data, breed=form.breed.data, 
                           age_months=form.age.data, health_status=form.health.data)
        db.session.add(animal)
        db.session.commit()
        flash('Livestock added!', 'success')
        return redirect(url_for('farm.livestock'))
    
    animals = Livestock.query.all()
    return render_template('livestock.html', form=form, animals=animals)

# --- TASK MANAGEMENT (Admin Only) ---
@farm.route('/assign_task', methods=['GET', 'POST'])
@login_required
def assign_task():
    if current_user.role != 'admin':
        flash('Access Denied', 'danger')
        return redirect(url_for('main.dashboard'))
        
    form = TaskForm()
    form.worker_id.choices = [(u.id, u.username) for u in User.query.filter_by(role='worker').all()]
    
    if form.validate_on_submit():
        task = Task(title=form.title.data, description=form.description.data, user_id=form.worker_id.data)
        db.session.add(task)
        db.session.commit()
        flash('Task Assigned!', 'success')
        return redirect(url_for('main.dashboard'))
        
    return render_template('assign_task.html', form=form)

@farm.route('/complete_task/<int:task_id>')
@login_required
def complete_task(task_id):
    task = Task.query.get_or_404(task_id)
    if task.worker == current_user or current_user.role == 'admin':
        task.status = 'Completed'
        db.session.commit()
        flash('Task marked as completed', 'success')
    return redirect(url_for('main.dashboard'))

@farm.route('/task/<int:task_id>')
@login_required
def task_detail(task_id):
    task = Task.query.get_or_404(task_id)
    
    if current_user.role != 'admin' and task.worker != current_user:
        flash('You do not have permission to view this task.', 'danger')
        return redirect(url_for('main.dashboard'))

    return render_template('task_detail.html', task=task)