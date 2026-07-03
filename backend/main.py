from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import json
from dotenv import load_dotenv
from google import genai

# -----------------------------
# Load Environment Variables
# -----------------------------
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=GEMINI_API_KEY)

# -----------------------------
# FastAPI App
# -----------------------------
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------
# Request Model
# -----------------------------
class TextRequest(BaseModel):
    text: str

# -----------------------------
# Home Endpoint
# -----------------------------
@app.get("/")
def home():
    return {
        "message": "Backend Running Successfully"
    }

# -----------------------------
# Test Gemini
# -----------------------------
@app.get("/test-ai")
def test_ai():

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents="Say hello in one sentence."
    )

    return {
        "reply": response.text
    }

# -----------------------------
# Generate Flashcards
# -----------------------------
@app.post("/generate")
def generate_flashcards(data: TextRequest):

    text = data.text

    prompt = f"""
Generate exactly 5 flashcards from the text below.

Return ONLY valid JSON.

Format:

{{
    "flashcards":[
        {{
            "question":"...",
            "answer":"..."
        }}
    ]
}}

Do not write markdown.
Do not write explanations.
Do not use ```json.

Text:

{text}
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    ai_text = response.text.strip()

    # Remove markdown if Gemini accidentally adds it
    ai_text = ai_text.replace("```json", "")
    ai_text = ai_text.replace("```", "")
    ai_text = ai_text.strip()

    try:
        flashcards = json.loads(ai_text)
        return flashcards

    except Exception as e:
        return {
            "error": "Gemini returned invalid JSON",
            "raw_response": ai_text,
            "details": str(e)
        }