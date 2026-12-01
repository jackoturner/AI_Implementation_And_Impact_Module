# Application Architecture

## Overview

The application uses a two-part architecture:

1. A Streamlit user interface for sign-in, review entry, prediction results and analytics.
2. A FastAPI backend that validates requests, loads the trained model and returns predictions or evaluation metrics.

```mermaid
flowchart LR
    User --> Login[Demonstration sign-in]
    Login --> UI[Streamlit dashboard]
    UI --> Predict[POST /predict]
    UI --> Metrics[GET /metrics]
    Predict --> Validation[Input validation]
    Validation --> Model[Saved TF-IDF and Linear SVM pipeline]
    Model --> Result[Sentiment and decision score]
    Metrics --> Evaluation[Stored evaluation metrics]
    Result --> UI
    Evaluation --> UI