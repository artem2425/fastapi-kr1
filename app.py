from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()

# список для хранения отзывов
feedbacks = []

# модель Feedback
class Feedback(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def check_bad_words(cls, value):
        banned_words = ["кринж", "рофл", "вайб"]

        text = value.lower()

        for word in banned_words:
            if word in text:
                raise ValueError("Использование недопустимых слов")

        return value


@app.get("/")
def root():
    return {"message": "Привет, FastAPI работает!"}


@app.post("/feedback")
def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)

    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }