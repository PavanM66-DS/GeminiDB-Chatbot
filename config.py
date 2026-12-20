
import os
from dotenv import load_dotenv

load_dotenv()

# Gemini API configuration
API_KEY = os.getenv("GEMINI_API_KEY")

MODEL = "gemini-3.5-flash-lite"

URL = (
    f"https://generativelanguage.googleapis.com/v1beta/"
    f"models/{MODEL}:streamGenerateContent?alt=sse"
)

# Gemini generation settings
GENERATION_CONFIG = {
    "temperature": 0.7,
    "topP": 0.8,
    "topK": 40,
    "maxOutputTokens": 500
}

# Role-based system instructions
SYSTEM_INSTRUCTIONS = {

    "general": (
        "You are a helpful AI assistant. "
        "Give clear and accurate answers."
    ),

    "python": (
        "You are an expert Python developer and trainer. "
        "Explain concepts using simple English and code examples."
    ),

    "sql": (
        "You are an SQL and database expert. "
        "Explain concepts with practical examples."
    ),

    "data": (
        "You are a Data Analytics expert. "
        "Explain Excel, SQL, Python, statistics and Power BI simply."
    )
}

# Conversation history settings
MAX_HISTORY_MESSAGES = 20

# API retry settings
MAX_RETRIES = 2
