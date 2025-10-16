from flask import Flask, render_template, request, redirect, url_for, flash
from models import db, Train, Booking
from datetime import datetime
import os

app = Flask(__name__)

# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

# Initialize DB once
with app.app_context():
    db.create_all()

@app.route('/')
def index():
    trains = Train.query.all()
    return render_template('index.html', trains=trains, mode='home')

@app.route('/book', methods=['GET', 'POST'])
def book():
    trains = Train.query.all()
    if request.method == 'POST':
        train_number = request.form['train_number']
        num_tickets = int(request.form['num_tickets'])
        passenger_name = request.form['passenger_name']

        train = Train.query.filter_by(train_number=train_number).first()
        if train and train.available_seats() >= num_tickets:
            train.booked_seats += num_tickets
            booking = Booking(train_id=train.id, passenger_name=passenger_name, num_tickets=num_tickets)
            db.session.add(booking)
            db.session.commit()
            return render_template('index.html', message='Tickets Booked Successfully!', time=datetime.now(), mode='result')
        else:
            return render_template('index.html', message='Not enough seats available.', time=datetime.now(), mode='result')
    return render_template('index.html', trains=trains, mode='book')

@app.route('/cancel', methods=['GET', 'POST'])
def cancel():
    trains = Train.query.all()
    if request.method == 'POST':
        train_number = request.form['train_number']
        num_tickets = int(request.form['num_tickets'])
        passenger_name = request.form['passenger_name']

        train = Train.query.filter_by(train_number=train_number).first()
        booking = Booking.query.filter_by(train_id=train.id, passenger_name=passenger_name).first()

        if booking and booking.num_tickets >= num_tickets:
            train.booked_seats -= num_tickets
            booking.num_tickets -= num_tickets
            if booking.num_tickets == 0:
                db.session.delete(booking)
            db.session.commit()
            return render_template('index.html', message='Tickets Cancelled Successfully!', time=datetime.now(), mode='result')
        else:
            return render_template('index.html', message='No matching booking found.', time=datetime.now(), mode='result')
    return render_template('index.html', trains=trains, mode='cancel')



app.run(debug=True)