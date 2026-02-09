from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

client = genai.Client(api_key=api_key)

try:
    models = client.models.list()
    print("✅ API Key works! Models available:")
    for m in models:
        print(" -", m.name)
except Exception as e:
    print("❌ Failed to list models.")
    print(e)
