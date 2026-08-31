from services.recommendation_engine import calculate_distance


def estimate_travel_time(distance_km):
    """
    Temporary travel-time estimate.
    Later this can be replaced with Google Maps travel time.
    """

    average_speed_kmh = 30

    travel_time = (distance_km / average_speed_kmh) * 60

    return max(5, round(travel_time))


def build_itinerary(
    recommendations,
    available_time,
    budget,
    start_lat=None,
    start_lon=None
):
    """
    Build an optimized itinerary.

    The planner considers:
    - Recommendation score
    - Distance from current location
    - Visit duration
    - Travel time
    - Budget
    """

    itinerary = []

    total_time = 0
    total_cost = 0

    current_lat = start_lat
    current_lon = start_lon

    remaining = recommendations.copy()

    while remaining:

        # ------------------------------------------------
        # Find the best next place
        # ------------------------------------------------

        candidates = []

        for recommendation in remaining:

            place = recommendation["place"]

            # Calculate distance from current location
            if current_lat is not None and current_lon is not None:

                distance = calculate_distance(
                    current_lat,
                    current_lon,
                    place["latitude"],
                    place["longitude"]
                )

            else:

                distance = recommendation["distance_km"]

            travel_time = estimate_travel_time(distance)

            visit_time = place["visit_duration"]
            entry_fee = place["entry_fee"] or 0

            required_time = travel_time + visit_time

            # Check whether this place can fit
            if total_time + required_time > available_time:
                continue

            if total_cost + entry_fee > budget:
                continue

            # ------------------------------------------------
            # Combined route score
            # ------------------------------------------------

            recommendation_score = recommendation["score"]

            # Nearby places receive a small bonus.
            if distance <= 2:
                distance_bonus = 10

            elif distance <= 5:
                distance_bonus = 5

            else:
                distance_bonus = 0

            route_score = (
                recommendation_score
                + distance_bonus
            )

            candidates.append({
                "recommendation": recommendation,
                "distance": distance,
                "travel_time": travel_time,
                "route_score": route_score
            })

        # No more places can fit
        if not candidates:
            break

        # ------------------------------------------------
        # Select best next place
        # ------------------------------------------------

        candidates.sort(
            key=lambda x: x["route_score"],
            reverse=True
        )

        selected = candidates[0]

        recommendation = selected["recommendation"]
        place = recommendation["place"]

        distance = selected["distance"]
        travel_time = selected["travel_time"]

        visit_time = place["visit_duration"]
        entry_fee = place["entry_fee"] or 0 

        # ------------------------------------------------
        # Add to itinerary
        # ------------------------------------------------

        itinerary.append({
            "order": len(itinerary) + 1,
            "place_id": place["id"],
            "name": place["name"],
            "visit_duration": visit_time,
            "travel_time": travel_time,
            "entry_fee": entry_fee,
            "distance_km": round(distance, 2),
            "recommendation_score": recommendation["score"],
            "reasons": recommendation["reasons"]
        })

        total_time += visit_time + travel_time
        total_cost += entry_fee 

        # Current location becomes selected place
        current_lat = place["latitude"]
        current_lon = place["longitude"]

        # Remove selected place
        remaining.remove(recommendation)

    return {
        "itinerary": itinerary,
        "total_visit_time": sum(
            item["visit_duration"]
            for item in itinerary
        ),
        "total_travel_time": sum(
            item["travel_time"]
            for item in itinerary
        ),
        "total_time": total_time,
        "total_entry_fee": total_cost
    }