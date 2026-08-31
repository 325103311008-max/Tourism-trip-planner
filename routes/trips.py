from flask import Blueprint, jsonify, request

from models import TouristPlace
from services.recommendation_engine import recommend_places
from services.itinerary import build_itinerary
from services.replanner import replan_trip
from services.sustainability import (
    find_sustainable_places,
    build_sustainable_itinerary
)
from flask_jwt_extended import jwt_required, get_jwt_identity

trips_bp = Blueprint(
    "trips",
    __name__,
    url_prefix="/api/trips"
)


@trips_bp.route("/plan", methods=["POST"])
@jwt_required()
def create_trip_plan():

    user_id = get_jwt_identity()

    data = request.get_json()

    # -----------------------------------------
    # Validate basic input
    # -----------------------------------------

    required_fields = [
        "start_lat",
        "start_lon",
        "budget",
        "available_time"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "error": f"{field} is required"
            }), 400

    start_lat = data["start_lat"]
    start_lon = data["start_lon"]

    budget = data["budget"]

    available_time = data["available_time"]

    categories = data.get(
        "categories",
        []
    )

    # -----------------------------------------
    # User preferences
    # -----------------------------------------

    preferences = {
        "budget": budget,
        "available_time": available_time,
        "categories": categories
    }

    # -----------------------------------------
    # Get tourist places
    # -----------------------------------------

    places = TouristPlace.query.all()

    # -----------------------------------------
    # Recommendation engine
    # -----------------------------------------
    for place in places:
        print(
        place.id,
        place.name,
        place.visit_duration
        )

    recommendations = recommend_places(
        places,
        preferences,
        start_lat,
        start_lon
    )

    # -----------------------------------------
    # Build itinerary
    # -----------------------------------------

    itinerary = build_itinerary(
    recommendations,
    available_time,
    budget,
    start_lat,
    start_lon
    )

    return jsonify({
        "success": True,

        "user_preferences": preferences,

        "recommendations": recommendations,

        "trip": itinerary
    })


@trips_bp.route("/replan", methods=["POST"])
@jwt_required()
def replan():

    data = request.get_json()

    required_fields = [
        "current_lat",
        "current_lon",
        "remaining_time",
        "remaining_budget"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "success": False,
                "error": f"{field} is required"
            }), 400

    current_lat = data["current_lat"]
    current_lon = data["current_lon"]

    remaining_time = data["remaining_time"]
    remaining_budget = data["remaining_budget"]

    excluded_place_ids = data.get(
        "excluded_place_ids",
        []
    )

    categories = data.get(
        "categories",
        []
    )

    result = replan_trip(
        current_lat=current_lat,
        current_lon=current_lon,
        remaining_time=remaining_time,
        remaining_budget=remaining_budget,
        excluded_place_ids=excluded_place_ids,
        categories=categories
    )

    return jsonify(result)

@trips_bp.route("/sustainable", methods=["POST"])
@jwt_required()
def sustainable_trip():

    data = request.get_json()

    required_fields = [
        "start_lat",
        "start_lon",
        "budget",
        "available_time"
    ]

    for field in required_fields:

        if field not in data:
            return jsonify({
                "success": False,
                "error": f"{field} is required"
            }), 400

    start_lat = data["start_lat"]
    start_lon = data["start_lon"]

    budget = data["budget"]
    available_time = data["available_time"]

    places = TouristPlace.query.all()

    # -----------------------------------------
    # Find sustainable places
    # -----------------------------------------

    sustainable_places = find_sustainable_places(
        places,
        start_lat,
        start_lon
    )

    # -----------------------------------------
    # Build sustainable itinerary
    # -----------------------------------------

    sustainable_itinerary = build_sustainable_itinerary(
        sustainable_places,
        available_time,
        budget,
        start_lat,
        start_lon
    )

    return jsonify({
        "success": True,

        "user_preferences": {
            "budget": budget,
            "available_time": available_time
        },

        "sustainable_places": sustainable_places,

        "trip": sustainable_itinerary
    })