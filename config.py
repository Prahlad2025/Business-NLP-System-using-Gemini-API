import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()  # loads .env file

class GeminiConfig:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if not self.api_key:
            raise ValueError("GEMINI_API_KEY not found in environment variables")

        genai.configure(api_key=self.api_key)
        self.generative_model = genai.GenerativeModel('gemini-2.0-flash')
        self.embeddings_model = "models/text-embedding-004"

    def get_generative_model(self):
        return self.generative_model

    def get_embeddings_model(self):
        return self.embeddings_model
