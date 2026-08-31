import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import app
from database import db
from models import TouristPlace


sample_places = [

    {
        "name": "Sample Heritage Site",
        "city": "Vijayawada",
        "description": "Sample tourist location for testing.",
        "entry_fee": 50,
        "visit_duration": 90,
        "opening_time": "09:00",
        "closing_time": "18:00",
        "best_time_to_visit": "Morning",
        "sustainability_information": "Walking and public transport are encouraged.",
        "category": "Heritage",
        "latitude": 16.5062,
        "longitude": 80.6480,
        "planner_notes": "Sample data for development testing."
    },

    {
        "name": "Sample Museum",
        "city": "Vijayawada",
        "description": "Sample museum for testing the recommendation engine.",
        "entry_fee": 100,
        "visit_duration": 120,
        "opening_time": "10:00",
        "closing_time": "17:00",
        "best_time_to_visit": "Afternoon",
        "sustainability_information": "Indoor attraction accessible using public transport.",
        "category": "Museum",
        "latitude": 16.5100,
        "longitude": 80.6400,
        "planner_notes": "Sample data for development testing."
    },

    {
        "name": "Sample Nature Park",
        "city": "Vijayawada",
        "description": "Sample nature destination.",
        "entry_fee": 30,
        "visit_duration": 120,
        "opening_time": "06:00",
        "closing_time": "18:00",
        "best_time_to_visit": "Morning",
        "sustainability_information": "Eco-friendly walking trails and conservation activities.",
        "category": "Nature",
        "latitude": 16.5150,
        "longitude": 80.6300,
        "planner_notes": "Sample data for development testing."
    }
]


with app.app_context():

    db.create_all()

    # Remove only tourist places.
    # DO NOT use db.drop_all() because it would delete users.

    TouristPlace.query.delete()

    for data in sample_places:
        place = TouristPlace(**data)
        db.session.add(place)

    db.session.commit()

    print("Tourist-place database seeded successfully.")