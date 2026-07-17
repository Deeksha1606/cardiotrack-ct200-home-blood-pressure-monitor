import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY not found!")


# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))


# Create Gemini model
gemini_model = genai.GenerativeModel("models/gemini-2.5-flash")

def generate_test_cases(content: str):
    """
    Generate 5 software QA test cases from the given content.
    """

    prompt = f"""
You are an experienced Software QA Engineer.

Generate EXACTLY 5 software QA test cases based on the following content.

Return ONLY valid JSON.

Format:

[
    {{
        "title": "",
        "steps": "",
        "expected_result": ""
    }}
]

Content:
{content}
"""

    try:
        response = gemini_model.generate_content(prompt)

        text = response.text.strip()

        # Remove markdown code blocks if Gemini returns them
        if text.startswith("```json"):
            text = text.replace("```json", "").replace("```", "").strip()
        elif text.startswith("```"):
            text = text.replace("```", "").strip()

        return json.loads(text)

    except json.JSONDecodeError:
        return {
            "error": "Gemini returned invalid JSON.",
            "raw_response": response.text
        }

    except Exception as e:
        return {
            "error": str(e)
        }