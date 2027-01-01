import joblib
from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Requirements Quality Classifier")
model = joblib.load("model.joblib")


class Requirement(BaseModel):
    text: str = Field(min_length=5, max_length=1000)


@app.post("/classify")
def classify(req: Requirement):
    p = float(model.predict_proba([req.text])[0][1])
    return {"label": "vague" if p >= 0.5 else "testable", "vague_probability": round(p, 3)}
