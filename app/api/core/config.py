import os
from dotenv import load_dotenv

# This tells Python to find the .env file
load_dotenv()

class Config:
    # Fetching the keys from .env
    WEATHER_KEY = os.getenv("WEATHER_API_KEY")
    MARKET_KEY = os.getenv("MARKET_API_KEY")
    GROQ_KEY = os.getenv("GROQ_API_KEY")
    DB_URL = os.getenv("DATABASE_URL")
    
    # Validation (Optional but recommended)
    @staticmethod
    def validate():
        if not Config.WEATHER_KEY:
            print("WARNING: WEATHER_API_KEY is missing!")
