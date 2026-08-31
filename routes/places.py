from flask import Blueprint, jsonify, request

from database import db
from models import TouristPlace


places_bp = Blueprint(
    "places",
    __name__,
    url_prefix="/api/places"
)


@places_bp.route("", methods=["GET"])
def get_places():

    places = TouristPlace.query.all()

    return jsonify([
        place.to_dict()
        for place in places
    ])


@places_bp.route("/<int:place_id>", methods=["GET"])
def get_place(place_id):

    place = db.session.get(
        TouristPlace,
        place_id
    )

    if not place:
        return jsonify({
            "error": "Tourist place not found"
        }), 404

    return jsonify(place.to_dict())


@places_bp.route("", methods=["POST"])
def create_place():

    data = request.get_json()

    required_fields = [
        "name",
        "visit_duration",
        "latitude",
        "longitude"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    place = TouristPlace(
        name=data["name"],
        city=data.get("city"),
        description=data.get("description"),
        entry_fee=data.get("entry_fee", 0),
        visit_duration=data["visit_duration"],
        opening_time=data.get("opening_time"),
        closing_time=data.get("closing_time"),
        best_time_to_visit=data.get(
            "best_time_to_visit"
        ),
        sustainability_information=data.get(
            "sustainability_information"
        ),
        category=data.get("category"),
        latitude=data["latitude"],
        longitude=data["longitude"]
    )

    db.session.add(place)
    db.session.commit()

    return jsonify(
        place.to_dict()
    ), 201