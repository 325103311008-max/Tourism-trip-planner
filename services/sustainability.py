from services.recommendation_engine import calculate_distance


SUSTAINABILITY_KEYWORDS = [
    "eco",
    "sustainable",
    "public transport",
    "walking",
    "cycling",
    "conservation",
    "environment",
    "green",
    "nature"
]


def calculate_sustainability_score(place, distance):
    """
    Calculate a sustainability score from 0-100.

    Factors:
    - Sustainability information
    - Walking/public transport/cycling
    - Shorter travel distance
    """

    score = 0
    reasons = []

    information = (
        place.sustainability_information or ""
    ).lower()

    # -----------------------------------------
    # 1. Sustainability information
    # -----------------------------------------

    matched_keywords = [
        keyword
        for keyword in SUSTAINABILITY_KEYWORDS
        if keyword in information
    ]

    if matched_keywords:

        score += min(
            len(matched_keywords) * 15,
            45
        )

        reasons.append(
            "Has sustainable tourism practices."
        )

    # -----------------------------------------
    # 2. Sustainable transportation
    # -----------------------------------------

    transport_keywords = [
        "walking",
        "public transport",
        "cycling"
    ]

    if any(
        keyword in information
        for keyword in transport_keywords
    ):

        score += 25

        reasons.append(
            "Can be accessed using sustainable transport options."
        )

    # -----------------------------------------
    # 3. Distance
    # -----------------------------------------

    if distance <= 2:

        score += 30

        reasons.append(
            "Short travel distance reduces unnecessary travel."
        )

    elif distance <= 5:

        score += 20

        reasons.append(
            "Relatively short travel distance."
        )

    elif distance <= 10:

        score += 10

        reasons.append(
            "Moderate travel distance."
        )

    else:

        reasons.append(
            "Longer travel distance."
        )

    score = max(0, min(score, 100))

    return score, reasons


def find_sustainable_places(
    places,
    start_lat,
    start_lon
):
    """
    Rank tourist places based on sustainability
    and travel distance.
    """

    sustainable_places = []

    for place in places:

        distance = calculate_distance(
            start_lat,
            start_lon,
            place.latitude,
            place.longitude
        )

        score, reasons = calculate_sustainability_score(
            place,
            distance
        )

        sustainable_places.append({
            "place": place.to_dict(),
            "distance_km": round(distance, 2),
            "sustainability_score": score,
            "reasons": reasons
        })

    sustainable_places.sort(
        key=lambda x: x["sustainability_score"],
        reverse=True
    )

    return sustainable_places


def build_sustainable_itinerary(
    sustainable_places,
    available_time,
    budget,
    start_lat,
    start_lon
):
    """
    Build an itinerary prioritizing sustainability,
    short travel distance, time and budget.
    """

    itinerary = []

    total_time = 0
    total_cost = 0

    current_lat = start_lat
    current_lon = start_lon

    remaining = sustainable_places.copy()

    while remaining:

        candidates = []

        for item in remaining:

            place = item["place"]

            distance = calculate_distance(
                current_lat,
                current_lon,
                place["latitude"],
                place["longitude"]
            )

            travel_time = max(
                5,
                round((distance / 30) * 60)
            )

            visit_time = place["visit_duration"]
            entry_fee = place["entry_fee"]

            required_time = (
                travel_time + visit_time
            )

            if total_time + required_time > available_time:
                continue

            if total_cost + entry_fee > budget:
                continue

            # Sustainability is the main priority.
            sustainability_score = item[
                "sustainability_score"
            ]

            # Small bonus for nearby places.
            if distance <= 2:
                distance_bonus = 10
            elif distance <= 5:
                distance_bonus = 5
            else:
                distance_bonus = 0

            route_score = (
                sustainability_score
                + distance_bonus
            )

            candidates.append({
                "item": item,
                "distance": distance,
                "travel_time": travel_time,
                "route_score": route_score
            })

        if not candidates:
            break

        candidates.sort(
            key=lambda x: x["route_score"],
            reverse=True
        )

        selected = candidates[0]

        item = selected["item"]
        place = item["place"]

        distance = selected["distance"]
        travel_time = selected["travel_time"]

        visit_time = place["visit_duration"]
        entry_fee = place["entry_fee"]

        itinerary.append({
            "order": len(itinerary) + 1,
            "place_id": place["id"],
            "name": place["name"],
            "distance_km": round(distance, 2),
            "travel_time": travel_time,
            "visit_duration": visit_time,
            "entry_fee": entry_fee,
            "sustainability_score": item[
                "sustainability_score"
            ],
            "reasons": item["reasons"]
        })

        total_time += (
            travel_time + visit_time
        )

        total_cost += entry_fee

        current_lat = place["latitude"]
        current_lon = place["longitude"]

        remaining.remove(item)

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