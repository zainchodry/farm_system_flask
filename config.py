import os

class Config:
    SQLALCHEMY_DATABASE_URI = 'sqlite:///farm.db'
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'super-secret-key'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
