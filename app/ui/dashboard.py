import httpx
import streamlit as st


API_BASE_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Sentiment Analytics Dashboard",
    page_icon="🎮",
    layout="centered",
)

st.title("Video Game Review Sentiment")
st.write(
    "Enter a review to classify its sentiment using the "
    "trained Linear SVM model."
)

st.info(
    "This tool provides decision support only. "
    "Predictions are not ground truth."
)

review_text = st.text_area(
    "Review text",
    placeholder=(
        "For example: The game has a great story and "
        "smooth controls, but the online mode needs work."
    ),
    height=180,
)

if st.button("Analyse review", type="primary"):
    cleaned_review = review_text.strip()

    if len(cleaned_review) < 10:
        st.error(
            "Enter at least 10 characters of review text."
        )
    else:
        try:
            response = httpx.post(
                f"{API_BASE_URL}/predict",
                json={"review_text": cleaned_review},
                timeout=15,
            )
            response.raise_for_status()

            prediction = response.json()

            sentiment = prediction["sentiment"].title()
            decision_score = prediction["decision_score"]

            st.success(
                f"Predicted sentiment: {sentiment}"
            )

            st.metric(
                "Model decision score",
                f"{decision_score:.3f}",
            )

            st.caption(prediction["score_note"])

        except httpx.HTTPError:
            st.error(
                "The prediction API is unavailable. "
                "Start the FastAPI server and try again."
            )

st.divider()

st.subheader("Model limitations")
st.write(
    "The model is more reliable for strongly positive "
    "or negative reviews than mixed or neutral reviews. "
    "It may misunderstand sarcasm, negation and "
    "context-dependent language."
)