from math import radians, sin, cos, sqrt, atan2


def calculate_distance(lat1, lon1, lat2, lon2):
    """
    Calculate approximate distance between two coordinates.
    Returns distance in kilometres.
    """

    R = 6371

    lat1 = radians(lat1)
    lon1 = radians(lon1)
    lat2 = radians(lat2)
    lon2 = radians(lon2)

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1)
        * cos(lat2)
        * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(
        sqrt(a),
        sqrt(1 - a)
    )

    return R * c


def calculate_recommendation_score(
    place,
    user_preferences,
    distance
):
    """
    Calculate recommendation score from 0-100.
    """

    score = 0
    reasons = []

    budget = user_preferences.get(
        "budget",
        float("inf")
    )

    available_time = user_preferences.get(
        "available_time",
        480
    )

    preferred_categories = user_preferences.get(
        "categories",
        []
    )

    # ------------------------------------------------
    # 1. BUDGET
    # ------------------------------------------------

    if place.entry_fee is None:

        # Unknown fee should NOT be treated as free.
        score += 0

        reasons.append(
            "Entry fee is unavailable; verify the current fee before visiting."
        )

    elif place.entry_fee <= budget:

        score += 25

        reasons.append(
            "Fits within your budget."
        )

    else:

        score -= 25

        reasons.append(
            "Entry fee is above your selected budget."
        )

    # ------------------------------------------------
    # 2. TIME
    # ------------------------------------------------

    if (
        place.visit_duration is not None
        and place.visit_duration <= available_time
    ):

        score += 20

        reasons.append(
            "Visit duration fits your available time."
        )

    elif place.visit_duration is not None:

        score -= 20

        reasons.append(
            "Visit duration is longer than your available time."
        )

    else:

        reasons.append(
            "Visit duration is unavailable."
        )

    # ------------------------------------------------
    # 3. CATEGORY
    # ------------------------------------------------

    if preferred_categories:

        place_category = (
            place.category or ""
        ).lower()

        category_matches = False

        for preferred in preferred_categories:

            preferred = preferred.lower().strip()

            # Exact category match
            if preferred == place_category:
                category_matches = True
                break

            # Support categories such as:
            # Beach/Nature
            # Temple/Heritage
            # Park/Scenic

            category_parts = [
                part.strip()
                for part in place_category.split("/")
            ]

            if preferred in category_parts:
                category_matches = True
                break

        if category_matches:

            score += 25

            reasons.append(
                f"Matches your preferred category: {place.category}."
            )

        else:

            score += 5

    else:

        score += 10

    # ------------------------------------------------
    # 4. DISTANCE
    # ------------------------------------------------

    if distance <= 3:

        score += 20

        reasons.append(
            "Very close to your starting location."
        )

    elif distance <= 7:

        score += 15

        reasons.append(
            "Reasonably close to your starting location."
        )

    elif distance <= 15:

        score += 8

        reasons.append(
            "Moderate travel distance."
        )

    else:

        score -= 5

        reasons.append(
            "Requires relatively more travel."
        )

    # ------------------------------------------------
    # 5. SUSTAINABILITY
    # ------------------------------------------------

    sustainability = (
        place.sustainability_information or ""
    ).lower()

    sustainability_keywords = [
        "eco",
        "sustainable",
        "public transport",
        "walking",
        "cycling",
        "conservation",
        "environment"
    ]

    if any(
        keyword in sustainability
        for keyword in sustainability_keywords
    ):

        score += 10

        reasons.append(
            "Supports sustainable tourism."
        )

    # ------------------------------------------------
    # FINAL SCORE
    # ------------------------------------------------

    score = max(
        0,
        min(score, 100)
    )

    return score, reasons


def recommend_places(
    places,
    user_preferences,
    start_lat,
    start_lon
):
    """
    Generate ranked tourist-place recommendations.
    """

    recommendations = []

    for place in places:

        # Skip places with invalid coordinates
        if (
            place.latitude is None
            or place.longitude is None
        ):
            continue

        distance = calculate_distance(
            start_lat,
            start_lon,
            place.latitude,
            place.longitude
        )

        score, reasons = calculate_recommendation_score(
            place,
            user_preferences,
            distance
        )

        recommendations.append({
            "place": place.to_dict(),
            "distance_km": round(
                distance,
                2
            ),
            "score": score,
            "reasons": reasons
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations