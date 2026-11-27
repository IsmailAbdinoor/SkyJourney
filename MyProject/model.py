from . import db
from flask_login import UserMixin


class User(db.Model,UserMixin):
    id=db.Column(db.Integer,primary_key=True,nullable=False)
    email=db.Column(db.String(150),unique=True,nullable=False)
    name=db.Column(db.String(150),nullable=False)
    password=db.Column(db.String(255),nullable=False)
    flights=db.relationship('Flight')

class Flight(db.Model):
    id=db.Column(db.Integer,primary_key=True,nullable=False)
    Flight_Number=db.Column(db.String(255),nullable=False)
    Craft_Name=db.Column(db.String(255),nullable=False)
    Departure_time=db.Column(db.String(150),nullable=False)
    Arrival_time=db.Column(db.String(150),nullable=False)
    notes=db.Column(db.String(150))
    passenger_id=db.Column(db.Integer,db.ForeignKey('user.id'))