from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class TextRequest(BaseModel):
    text: str


@app.get("/")
def home():
    return {
        "message": "Backend Running Successfully"
    }


@app.post("/generate")
def generate_flashcards(data: TextRequest):

    text = data.text

    return {
        "flashcards": [
            {
                "question": "How many characters?",
                "answer": str(len(text))
            },
            {
                "question": "First 50 characters",
                "answer": text[:50]
            }
        ]
    }