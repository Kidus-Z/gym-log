from datetime import date
from pydantic import BaseModel
from pathlib import Path




class WorkoutSet(BaseModel):
    weight_kg: float|  None = None
    reps: int

class Exercise(BaseModel):
    name: str
    sets: list[WorkoutSet]

class Workout(BaseModel):
    date: date
    raw_text: str
    exercises: list[Exercise]

text = Path("samples/workout_01.json").read_text(encoding="utf-8")
print(Workout.model_validate_json(text))