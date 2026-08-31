from database import db



class User(db.Model):
    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100), nullable=False)

    username = db.Column(
        db.String(50),
        unique=True,
        nullable=False
    )

    email = db.Column(
        db.String(120),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "username": self.username,
            "email": self.email
        }




class TouristPlace(db.Model):
    __tablename__ = "tourist_places"

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(200), nullable=False)

    city = db.Column(db.String(100), nullable=True)

    description = db.Column(db.Text, nullable=True)

    entry_fee = db.Column(
            db.Float,
            nullable=True,
            default=None
    )

    visit_duration = db.Column(db.Integer, nullable=False)
    # Duration in minutes

    opening_time = db.Column(db.String(10), nullable=True)

    closing_time = db.Column(db.String(10), nullable=True)

    best_time_to_visit = db.Column(db.String(100), nullable=True)

    sustainability_information = db.Column(db.Text, nullable=True)

    category = db.Column(db.String(100), nullable=True)

    latitude = db.Column(db.Float, nullable=False)

    longitude = db.Column(db.Float, nullable=False)

    planner_notes = db.Column(db.Text, nullable=True)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "city": self.city,
            "description": self.description,
            "entry_fee": self.entry_fee,
            "visit_duration": self.visit_duration,
            "opening_time": self.opening_time,
            "closing_time": self.closing_time,
            "best_time_to_visit": self.best_time_to_visit,
            "sustainability_information": self.sustainability_information,
            "category": self.category,
            "latitude": self.latitude,
            "longitude": self.longitude,
            "planner_notes": self.planner_notes
        }





    