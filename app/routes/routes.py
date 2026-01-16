from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Task, Livestock, Crop, User

main = Blueprint('main', __name__)

@main.route('/')
@main.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        total_workers = User.query.filter_by(role='worker').count()
        livestock_count = Livestock.query.count()
        pending_tasks = Task.query.filter_by(status='Pending').count()
        recent_tasks = Task.query.order_by(Task.created_at.desc()).limit(5).all()
        
        return render_template('dashboard.html', 
                               workers=total_workers, 
                               livestock=livestock_count, 
                               tasks=pending_tasks,
                               recent_tasks=recent_tasks)
    else:
        my_tasks = Task.query.filter_by(user_id=current_user.id, status='Pending').all()
        return render_template('worker_dashboard.html', tasks=my_tasks)