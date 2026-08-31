from flask import Blueprint, request, jsonify

from services.gemini_service import ask_gemini

ai_bp = Blueprint(
    "ai",
    __name__,
    url_prefix="/api/ai"
)


@ai_bp.route("/chat", methods=["POST"])
def ai_chat():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "error": "Request body is required."
        }), 400

    message = data.get("message")

    if not message or not message.strip():
        return jsonify({
            "success": False,
            "error": "Message is required."
        }), 400

    # Optional context sent by the frontend/backend
    trip_context = data.get("trip_context", "")

    prompt = f"""
You are the AI travel assistant for a tourism trip-planning application.

Your job is to help users understand their trip, tourist places,
recommendations, itinerary, travel planning, sustainability and
general tourism-related questions.

Important rules:
- Give practical and concise answers.
- If trip context is provided, use it.
- Do not invent exact prices, opening hours, routes or real-time
  information when it is not provided.
- The application's recommendation engine and route system are
  responsible for calculating the actual itinerary.
- You are the conversational assistant, not the primary trip-planning
  algorithm.

Trip context:
{trip_context}

User question:
{message}
"""

    result = ask_gemini(prompt)

    return jsonify(result)