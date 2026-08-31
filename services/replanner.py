from models import TouristPlace
from services.recommendation_engine import recommend_places
from services.itinerary import build_itinerary


def replan_trip(
    current_lat,
    current_lon,
    remaining_time,
    remaining_budget,
    excluded_place_ids=None,
    categories=None
):
    """
    Recalculate a trip using the user's current location,
    remaining time and remaining budget.
    """

    if excluded_place_ids is None:
        excluded_place_ids = []

    if categories is None:
        categories = []

    # Get all tourist places
    places = TouristPlace.query.all()

    # Remove places that should not be considered
    available_places = [
        place
        for place in places
        if place.id not in excluded_place_ids
    ]

    # User preferences for recommendation engine
    preferences = {
        "budget": remaining_budget,
        "available_time": remaining_time,
        "categories": categories
    }

    # Generate new recommendations
    recommendations = recommend_places(
        available_places,
        preferences,
        current_lat,
        current_lon
    )

    # Build new itinerary
    itinerary = build_itinerary(
    recommendations,
    remaining_time,
    remaining_budget,
    current_lat,
    current_lon
    )

    return {
        "success": True,
        "remaining_time": remaining_time,
        "remaining_budget": remaining_budget,
        "recommendations": recommendations,
        "trip": itinerary
    }