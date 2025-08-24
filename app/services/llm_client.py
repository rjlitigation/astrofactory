import os
import google.generativeai as genai
from dotenv import load_dotenv

# load .env
load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME", "gemini-1.5-flash")

# configure client
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel(MODEL_NAME)

def generate_horoscope(sign: str, date: str) -> str:
    """Generate horoscope for a sign using Gemini."""
    prompt = f"Write a daily horoscope for the zodiac sign {sign} for {date}. Make it 3-4 sentences, simple and engaging, easy to understand in India context."
    response = model.generate_content(prompt)
    return response.text.strip()

def generate_compatibility(sign1: str, sign2: str) -> str:
    """Generate a compatibility report between two zodiac signs using Gemini."""
    prompt = f"""
    Write a compatibility report between {sign1} and {sign2}.
    Cover love, friendship, and career in 3-4 paragraphs.
    Keep it engaging, positive, and easy to understand.
    """
    response = model.generate_content(prompt)
    return response.text.strip()
