from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from fastapi import APIRouter
from pydantic import BaseModel, Field

MODEL_PATH = Path(__file__).resolve().parent.parent / "models" / "segmentation_model.joblib"
saved = joblib.load(MODEL_PATH)
model, scaler, FEATURES = saved["model"], saved["scaler"], saved["features"]
centres = scaler.inverse_transform(model.cluster_centers_)

# (name, typical profile in FEATURES order, colour, action)
PROFILES = [
    ("Premium loyalists", [42, 106000, 83, 36, 320], "#8b5cf6", "Offer loyalty rewards."),
    ("Young enthusiasts", [23, 39000, 80, 30, 111], "#ec4899", "Offer affordable bundles."),
    ("Careful high earners", [52, 105000, 22, 11, 241], "#0ea5e9", "Recommend quality products."),
    ("Mid-range regulars", [39, 64000, 50, 18, 135], "#10b981", "Cross-sell related products."),
    ("Budget shoppers", [46, 32000, 24, 9, 48], "#f59e0b", "Send discounts."),
]
reference = scaler.transform(pd.DataFrame([p[1] for p in PROFILES], columns=FEATURES))

router = APIRouter(tags=["segmentation"])


class Customer(BaseModel):
    Age: float = Field(ge=18, le=100)
    AnnualIncome: float = Field(ge=0)
    SpendingScore: float = Field(ge=1, le=100)
    PurchaseFrequency: float = Field(ge=0)
    AveragePurchaseValue: float = Field(ge=0)


@router.post("/predict")
def predict(customer: Customer):
    row = pd.DataFrame([customer.model_dump()])[FEATURES]
    cluster = int(model.predict(scaler.transform(row))[0])
    distances = np.linalg.norm(reference - model.cluster_centers_[cluster], axis=1)
    name, _, colour, action = PROFILES[int(distances.argmin())]

    return {
        "cluster": cluster,
        "segment": name,
        "colour": colour,
        "action": action,
        "typical": dict(zip(FEATURES, centres[cluster].round(1).tolist())),
    }