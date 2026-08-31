from google import genai
import os


# Create Gemini client using the API key
client = genai.Client(
    api_key=os.environ.get("GEMINI_API_KEY")
)


def ask_gemini(prompt):
    """
    Send a prompt to Gemini and return the response.
    """

    if not os.environ.get("GEMINI_API_KEY"):
        return {
            "success": False,
            "error": "Gemini API key is not configured."
        }

    try:

        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        return {
            "success": True,
            "response": response.text
        }

    except Exception as error:

        return {
            "success": False,
            "error": str(error)
        }