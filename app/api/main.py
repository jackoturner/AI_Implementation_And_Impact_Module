from contextlib import asynccontextmanager
from pathlib import Path

import joblib
from fastapi import FastAPI
from fastapi.responses import JSONResponse


PROJECT_ROOT = Path(__file__).resolve().parents[2]
MODEL_PATH = PROJECT_ROOT / "models" / (
    "linear_svm_sentiment_pipeline.joblib"
)

model = None
model_load_error = None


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