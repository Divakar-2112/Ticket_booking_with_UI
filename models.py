from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Train(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    train_number = db.Column(db.String(10), unique=True, nullable=False)
    train_name = db.Column(db.String(100), nullable=False)
    total_seats = db.Column(db.Integer, default=100)
    booked_seats = db.Column(db.Integer, default=0)

    def available_seats(self):
        return self.total_seats - self.booked_seats

    def view_train(self):
        return f"{self.train_name} ({self.train_number}) - Available: {self.available_seats()}"

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    train_id = db.Column(db.Integer, db.ForeignKey('train.id'), nullable=False)
    passenger_name = db.Column(db.String(100), nullable=False)
    num_tickets = db.Column(db.Integer, nullable=False)
