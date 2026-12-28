from fastapi import FastAPI
from models import Workout

app= FastAPI()

@app.get("/")
def home():
    return {"message": "gym log is running"}

@app.post("/workouts")
def workout(workout: Workout):
    return workout