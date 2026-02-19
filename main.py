from fastapi import FastAPI
from fastapi.responses import FileResponse
from typing import List
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Контрольная работа №1")

# ========== ЗАДАНИЕ 1.1 ==========
@app.get("/")
async def read_root():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

# ========== ЗАДАНИЕ 1.2 ==========
@app.get("/html")
async def get_html():
    return FileResponse("index.html")

# ========== ЗАДАНИЕ 1.3 ==========
class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
async def calculate(numbers: Numbers):
    return {"result": numbers.num1 + numbers.num2}

# ========== ЗАДАНИЕ 1.4 ==========
class User(BaseModel):
    name: str
    id: int

my_user = User(name="Иванов Иван Иванович", id=1)

@app.get("/users")
async def get_user():
    return my_user

# ========== ЗАДАНИЕ 1.5 ==========
class UserWithAge(BaseModel):
    name: str
    age: int

@app.post("/user")
async def check_user(user: UserWithAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

# ========== ЗАДАНИЕ 2.1 ==========
class Feedback(BaseModel):
    name: str
    message: str

feedbacks: List[Feedback] = []

@app.post("/feedback")
async def create_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }

# ========== ЗАДАНИЕ 2.2 ==========
class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)
    
    @field_validator('message')
    @classmethod
    def check_bad_words(cls, v: str) -> str:
        bad_words = ['кринж', 'рофл', 'вайб']
        v_lower = v.lower()
        
        for word in bad_words:
            if word in v_lower:
                raise ValueError(f'Использование недопустимых слов: "{word}"')
        
        return v

validated_feedbacks: List[FeedbackValidated] = []

@app.post("/feedback-validated")
async def create_feedback_validated(feedback: FeedbackValidated):
    validated_feedbacks.append(feedback)
    return {
        "message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."
    }

@app.get("/feedbacks")
async def get_all_feedbacks():
    return {
        "regular_feedbacks": feedbacks,
        "validated_feedbacks": validated_feedbacks
    }
