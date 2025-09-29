import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY','dev-secret')
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL','mysql+pymysql://root:bosedk%4012345@localhost:3306/booking_db')
    SQLALCHEMY_TRACK_MODIFICATIONS = False
