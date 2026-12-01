from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

from app.api.metrics import FINAL_MODEL_METRICS

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "models" / (
    "linear_svm_sentiment_pipeline.joblib"
)

model = None
model_load_error = None


class PredictionRequest(BaseModel):
    review_text: str = Field(
        ...,
        max_length=5_000,
        description="E-commerce review text to analyse.",
    )

    @field_validator("review_text")
    @classmethod
    def validate_review_text(cls, value: str) -> str:
        cleaned_value = value.strip()

        if len(cleaned_value) < 10:
            raise ValueError(
                "Review text must contain at least 10 characters."
            )

        return cleaned_value


class PredictionResponse(BaseModel):
    sentiment: str
    decision_score: float
    score_note: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    global model, model_load_error

    try:
        model = joblib.load(MODEL_PATH)
        model_load_error = None
    except FileNotFoundError:
        model = None
        model_load_error = "Saved model file was not found."

    yield


app = FastAPI(
    title="E-Commerce Sentiment Analytics API",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health")
def health_check():
    if model is None:
        return JSONResponse(
            status_code=503,
            content={
                "status": "unavailable",
                "model_loaded": False,
                "detail": model_load_error,
            },
        )

    return {
        "status": "healthy",
        "model_loaded": True,
        "model_name": "Tuned Linear SVM",
    }

@app.get("/metrics")
def get_model_metrics():
    return FINAL_MODEL_METRICS


@app.post("/predict", response_model=PredictionResponse)
def predict_sentiment(
    request: PredictionRequest,
) -> PredictionResponse:
    if model is None:
        raise HTTPException(
            status_code=503,
            detail="The prediction model is unavailable.",
        )

    predicted_sentiment = str(
        model.predict([request.review_text])[0]
    )

    decision_scores = model.decision_function(
        [request.review_text]
    )

    classifier = model.named_steps["model"]
    class_labels = list(classifier.classes_)
    predicted_index = class_labels.index(
        predicted_sentiment
    )

    return PredictionResponse(
        sentiment=predicted_sentiment,
        decision_score=float(
            decision_scores[0][predicted_index]
        ),
        score_note=(
            "This is a Linear SVM decision score, "
            "not a probability."
        ),
    )