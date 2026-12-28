from datetime import date
from pydantic import BaseModel

class WorkoutSet(BaseModel):
    weight_kg: float|  None = None
    reps: int

class Exercise(BaseModel):
    name: str
    sets: list[WorkoutSet]

print(Exercise(name="bench", sets=[WorkoutSet(weight_kg=60, reps=12), WorkoutSet(reps=10)]))