from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from models import User, UserAge, UserResponse, Feedback
from typing import List

app = FastAPI()

feedbacks_db: List[Feedback] = []

@app.get("/", response_class=FileResponse)
async def read_root():
    return "index.html"

@app.get("/welcome")
async def welcome():
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}

@app.post("/calculate")
async def calculate(num1: int, num2: int):
    return {"result": num1 + num2}

current_user_obj = User(name="Антон Бурда", id=1)

@app.get("/users")
async def get_users():
    return current_user_obj

@app.post("/user", response_model=UserResponse)
async def create_user_logic(user: UserAge):
    is_adult = user.age >= 18
    return UserResponse(name=user.name, age=user.age, is_adult=is_adult)

@app.post("/feedback")
async def post_feedback(feedback: Feedback):
    feedbacks_db.append(feedback)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
