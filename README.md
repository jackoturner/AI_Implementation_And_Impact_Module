# E-Commerce Sentiment Analytics Dashboard

This project analyses Video Game product reviews and predicts whether a review expresses negative, neutral or positive sentiment.

The project compares three supervised machine-learning models:

- Multinomial Naive Bayes
- Logistic Regression
- Tuned Linear Support Vector Machine

The final deployed model is a tuned Linear SVM using TF-IDF text features.

## Project Structure

```text
app/            # FastAPI backend and Streamlit dashboard
data/           # Local raw and processed data files
docs/           # Architecture, processing and testing documentation
notebooks/      # Data analysis, modelling and evaluation notebooks
scripts/        # Dataset download script
src/            # Reusable data-processing code
tests/          # Automated API tests
```

## Dataset

The project uses the Video Games 5-core subset from the UCSD Amazon Reviews dataset.

The original dataset and processed files are intentionally excluded from Git because of their size. Dataset-selection and processing decisions are documented in the `docs/` directory.

## Running the Project

### 1. Create the local environment

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

### 2. Download and prepare the dataset

```bash
./scripts/download_video_games_data.sh
python -m src.data.prepare_dataset
python -m src.data.create_model_sample
```

### 3. Train and save the final model

Run the notebooks in numerical order.

The final model evaluation notebook creates the local model file:

```text
models/linear_svm_sentiment_pipeline.joblib
```

### 4. Run the application

Open two terminals from the project root.

Terminal 1:

```bash
uvicorn app.api.main:app --reload
```

Terminal 2:

```bash
streamlit run app/ui/dashboard.py
```

Then open the Streamlit address shown in the terminal, usually:

```text
http://localhost:8501
```

Use the local demonstration credentials:

```text
Username: demo_user
Password: demo123
```

## API Endpoints

| Endpoint | Purpose |
| --- | --- |
| `GET /health` | Confirms that the API and saved model are available. |
| `POST /predict` | Validates review text and returns predicted sentiment with a Linear SVM decision score. |
| `GET /metrics` | Returns final model metrics and data for the analytics dashboard. |

FastAPI documentation is available at:

```text
http://127.0.0.1:8000/docs
```

## Testing

Run automated tests:

```bash
python -m pytest -q
```

Manual test steps and successful test outcomes are recorded in `docs/test-plan.md`.