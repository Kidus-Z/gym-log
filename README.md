# Gym-Log

An API for workout logs, built with FastAPI and Pydantic. The goal is to type a workout the way you would in your notes app and get clean, structured data back.

**Status: in progress.** The API validates structured workouts today. Turning free text into that structure, and saving it, come next.

## Example

The target is to turn this note:

```
lat pulldown 60kg 12 10 8
```

into this:

```json
{
  "date": "2026-12-27",
  "raw_text": "lat pulldown 60kg 12 10 8",
  "exercises": [
    {
      "name": "lat pulldown",
      "sets": [
        { "weight_kg": 60, "reps": 12 },
        { "weight_kg": 60, "reps": 10 },
        { "weight_kg": 60, "reps": 8 }
      ]
    }
  ]
}
```

`POST /workouts` already accepts that JSON. Bad data, such as a weight of `"banana"`, is rejected with a 422 error. If a note doesn't mention a weight, `weight_kg` is `null` rather than a guess.

## Run it

```bash
git clone https://github.com/Kidus-Z/gym-log.git
cd gym-log
pip install -r requirements.txt
uvicorn main:app --reload
```

Try it at http://localhost:8000/docs, using `samples/workout_01.json` as the request body.

## Roadmap

- [x] Data models for workouts, exercises and sets
- [x] `POST /workouts` with validation
- [ ] Save workouts to MySQL
- [ ] Extract workouts from free text with an LLM
- [ ] Measure extraction accuracy on 20 real notes
- [ ] Simple web page
