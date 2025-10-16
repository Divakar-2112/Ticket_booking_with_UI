from app import db, Train, app

with app.app_context():
    db.session.add_all([
        Train(train_number='126578', train_name='Cheran Express', total_seats=250),
        Train(train_number='112367', train_name='Kovai Express', total_seats=100),
        Train(train_number='113456', train_name='Local Express', total_seats=280),
        Train(train_number='114567', train_name='Intercity Express', total_seats=150),
        Train(train_number='115678', train_name='Superfast Express', total_seats=200)
    ])
    db.session.commit()
    print("Trains added.")
