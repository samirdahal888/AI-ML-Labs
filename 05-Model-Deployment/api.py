# Step 2: load the saved model and answer requests
import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
model = joblib.load("model.joblib")    # runs once, when the API starts


class Passenger(BaseModel):
    Pclass: int     # 1, 2 or 3
    Sex: int        # 0 = male, 1 = female
    Age: float


@app.post("/predict")
def predict(passenger: Passenger):     # runs on every request
    row = pd.DataFrame([passenger.model_dump()])
    chance = model.predict_proba(row)[0, 1]
    return {"survived": bool(chance >= 0.5), "chance": round(float(chance), 2)}
