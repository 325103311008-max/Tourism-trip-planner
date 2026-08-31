from datetime import datetime


def calculate_safety_score(place):
    """
    Calculate a basic safety score for a tourist place.
    Score is between 0 and 100.
    """

    score = 70
    reasons = []

    # Defined operating hours
    if place.opening_time and place.closing_time:
        score += 10
        reasons.append(
            "The place has defined opening and closing hours."
        )

    # Visitor information available
    if place.planner_notes:
        score += 5
        reasons.append(
            "Visitor planning information is available."
        )

    # Sustainability / managed tourism information
    if place.sustainability_information:
        score += 5
        reasons.append(
            "Tourism and visitor information is available."
        )

    score = min(score, 100)

    return score, reasons


def get_safety_information(place):
    """
    Generate safety information for a tourist place.
    """

    score, reasons = calculate_safety_score(place)

    warnings = []

    # -----------------------------------------
    # Opening-hours warning
    # -----------------------------------------

    if place.opening_time and place.closing_time:

        try:
            opening = datetime.strptime(
                place.opening_time,
                "%H:%M"
            ).time()

            closing = datetime.strptime(
                place.closing_time,
                "%H:%M"
            ).time()

            current_time = datetime.now().time()

            if current_time < opening or current_time > closing:

                warnings.append(
                    "The place may currently be closed."
                )

        except ValueError:
            pass

    # -----------------------------------------
    # General safety recommendations
    # -----------------------------------------

    safety_recommendations = [
        "Stay within designated visitor areas.",
        "Follow instructions from local authorities and staff.",
        "Keep personal belongings secure.",
        "Avoid isolated areas, especially after dark.",
        "Keep emergency contact information accessible."
    ]

    # -----------------------------------------
    # Emergency contacts
    # -----------------------------------------

    emergency_contacts = {
        "national_emergency": "112",
        "police": "100",
        "ambulance": "108",
        "fire": "101"
    }

    return {
        "place_id": place.id,
        "place_name": place.name,
        "safety_score": score,
        "opening_time": place.opening_time,
        "closing_time": place.closing_time,
        "warnings": warnings,
        "safety_recommendations": safety_recommendations,
        "emergency_contacts": emergency_contacts,
        "reasons": reasons
    }