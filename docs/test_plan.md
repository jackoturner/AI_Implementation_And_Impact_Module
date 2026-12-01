# Manual Test Plan

## Automated Tests

Run the automated API tests from the project root:

```bash
python -m pytest -q
```
## Manual Tests

Expected result: four passing tests covering the health endpoint, valid prediction, invalid short text and metrics endpoint.


| ID | Test | Steps | Expected result | Result |
| --- | --- | --- | --- | --- |
| MT-01 | Valid sign-in | Open the Streamlit dashboard and sign in with `demo_user` / `demo123`. | The dashboard becomes available. | Passed, I was able to use the login to enter the dashboard. |
| MT-02 | Invalid sign-in | Attempt to sign in with incorrect credentials. | An error is displayed and dashboard access is denied. | Passed, I was unable to access dashboard with incorrect credentials. |
| MT-03 | Sign out | Sign in, then select **Sign out** in the sidebar. | The sign-in screen is shown again. | Passed, I am able to sign out and then unable to re-access the dashboard without logging in. |
| MT-04 | Valid prediction | Submit a review containing at least 10 characters. | Passed, a sentiment prediction and labelled decision score are displayed. | I was able to submit multiple reviews and have each be successfully predicted with a sentiment and score. |
| MT-05 | Invalid prediction | Submit a review shorter than 10 characters. | A validation error is displayed. | Passed, I was unable to submit a review for analysis under 10 characters or empty. |
| MT-06 | API health | Open `http://127.0.0.1:8000/health`. | The response confirms the model is loaded. | Passed, I am greeted with the json "{"status":"healthy","model_loaded":true,"model_name":"Tuned Linear SVM"}". |
| MT-07 | API documentation | Open `http://127.0.0.1:8000/docs`. | The health, prediction and metrics endpoints are visible. | Passed, I was able to view all the endpoints. |
| MT-08 | Analytics dashboard | Open the **Model analytics** tab. | Accuracy, macro F1, class-F1, class-distribution and comparison charts appear. | Passed, all charts appear as well as held-out scores. |	


## Test Environment
- Operating system: macOS
- Python environment: local virtual environment
- Backend: FastAPI and Uvicorn
- Frontend: Streamlit
- Model: Tuned Linear SVM with TF-IDF features