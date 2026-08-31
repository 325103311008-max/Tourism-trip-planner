from flask import Blueprint, jsonify

from models import TouristPlace
from services.safety import get_safety_information


safety_bp = Blueprint(
    "safety",
    __name__,
    url_prefix="/api/safety"
)


@safety_bp.route("/<int:place_id>", methods=["GET"])
def get_place_safety(place_id):

    place = TouristPlace.query.get(place_id)

    if not place:
        return jsonify({
            "success": False,
            "error": "Tourist place not found"
        }), 404

    safety = get_safety_information(place)

    return jsonify({
        "success": True,
        "safety": safety
    })