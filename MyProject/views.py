from flask import Blueprint,render_template,request,flash,redirect,url_for
from flask_login import login_required,current_user
from .model import Flight
from . import db

views=Blueprint('views',__name__)


@views.route('/')
def home():
    return render_template("index.html")

@views.route('/mainPage')
def mainPage():
    flights = Flight.query.filter_by(
        passenger_id=current_user.id
    ).order_by(Flight.id.desc()).all()
    return render_template("dashboard.html",flights=flights)

@views.route("/addFlight",methods=['GET','POST'])
@login_required
def addFlight():
    if request.method =='POST':
        flight_number=request.form.get("flight_number")
        craft_name=request.form.get("craft_name")
        departure=request.form.get("departure")
        arrival_time=request.form.get("arrival_time")
        notes=request.form.get("notes")
        
        new_flight=Flight(Flight_Number=flight_number,Craft_Name=craft_name,Departure_time=departure,Arrival_time=arrival_time,notes=notes,passenger_id=current_user.id)
        db.session.add(new_flight)
        db.session.commit()
        flash("Saved", category='success')
              
    return render_template("flight_form.html")

@views.route('/editFlight/<int:flight_id>', methods=['GET', 'POST'])
@login_required
def editFlight(flight_id):

    flight = Flight.query.filter_by(
        id=flight_id,
        passenger_id=current_user.id
    ).first_or_404()

    if request.method == 'POST':
        flight.Flight_Number = request.form.get('flight_number')
        flight.Craft_Name = request.form.get('craft_name')
        flight.Departure_time = request.form.get('departure')
        flight.Arrival_time = request.form.get('arrival_time')
        flight.notes = request.form.get('notes')

        db.session.commit()

        flash("Flight updated successfully!", category="success")
        return redirect(url_for('views.mainPage'))

    return render_template("flight_form.html", flight=flight)

@views.route('/deleteFlight/<int:flight_id>', methods=['POST'])
@login_required
def deleteFlight(flight_id):

    flight = Flight.query.filter_by(
        id=flight_id,
        passenger_id=current_user.id
    ).first_or_404()

    db.session.delete(flight)
    db.session.commit()

    flash("Flight deleted successfully!", category="success")
    return redirect(url_for('views.mainPage'))