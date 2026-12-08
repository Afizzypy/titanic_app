import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Titanic Survival Prediction API")

# Load your trained ML pipeline
model = joblib.load("titanic_pipeline.pkl")

# Define the passenger data format expected by the API
class Passenger(BaseModel):
    Pclass: int = 3          # 1, 2, or 3
    Sex: str = "male"        # "male" or "female"
    Age: float = 29.0
    SibSp: int = 0           # Siblings/spouses aboard
    Parch: int = 0           # Parents/children aboard
    Fare: float = 15.0
    Cabin: str | None = None
    Embarked: str = "S"      # "C", "Q", or "S"

@app.get("/")
def home():
    return {"message": "Titanic Survival API is running! Go to /docs to test it."}

@app.post("/predict")
def predict(passenger: Passenger):
    # Convert input into a 1-row DataFrame matching your pipeline's columns
    data = pd.DataFrame([passenger.model_dump()])
    
    prediction = int(model.predict(data)[0])
    probability = float(model.predict_proba(data)[0][1])
    
    return {
        "survived": prediction,
        "survival_probability": round(probability, 4),
        "result": "Survived" if prediction == 1 else "Did Not Survive"
    }