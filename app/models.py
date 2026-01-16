from app.extenshions import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(20), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(60), nullable=False)
    role = db.Column(db.String(10), nullable=False, default='worker')
    tasks = db.relationship('Task', backref='worker', lazy=True)

class Livestock(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tag_id = db.Column(db.String(20), unique=True, nullable=False)
    breed = db.Column(db.String(50), nullable=False)
    health_status = db.Column(db.String(20), default='Healthy')
    age_months = db.Column(db.Integer)

class Crop(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    planting_date = db.Column(db.DateTime, default=datetime.utcnow)
    harvest_date = db.Column(db.DateTime)
    status = db.Column(db.String(20), default='Growing')

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    status = db.Column(db.String(20), default='Pending')
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
