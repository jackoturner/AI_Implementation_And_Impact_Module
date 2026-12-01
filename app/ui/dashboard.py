from auth import (
    render_user_sidebar,
    require_demo_login,
)

import httpx
import pandas as pd
import streamlit as st


API_BASE_URL = "http://127.0.0.1:8000"


st.set_page_config(
    page_title="Sentiment Analytics Dashboard",
    page_icon="🎮",
    layout="wide",
)

if not require_demo_login():
    st.stop()

render_user_sidebar()

st.title("Video Game Review Sentiment Dashboard")

prediction_tab, analytics_tab = st.tabs(
    ["Review analysis", "Model analytics"]
)

with prediction_tab:
    st.subheader("Analyse a review")

    st.write(
        "Enter a review to classify its sentiment using "
        "the trained Linear SVM model."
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

with analytics_tab:
    st.subheader("Model evaluation summary")

    try:
        metrics_response = httpx.get(
            f"{API_BASE_URL}/metrics",
            timeout=10,
        )
        metrics_response.raise_for_status()

        metrics = metrics_response.json()

        first_column, second_column = st.columns(2)

        first_column.metric(
            "Held-out test accuracy",
            f"{metrics['accuracy']:.2%}",
        )
        second_column.metric(
            "Held-out test macro F1-score",
            f"{metrics['macro_f1']:.4f}",
        )

        st.caption(
            f"Selected model: {metrics['model_name']}"
        )

        st.subheader("F1-score by sentiment class")

        class_f1_data = pd.DataFrame(
            metrics["class_f1_scores"].items(),
            columns=["Sentiment", "F1-score"],
        ).set_index("Sentiment")

        st.bar_chart(class_f1_data)

        st.subheader("Held-out test-set class distribution")

        class_support_data = pd.DataFrame(
            metrics["test_set_support"].items(),
            columns=["Sentiment", "Review count"],
        ).set_index("Sentiment")

        st.bar_chart(class_support_data)

        st.subheader("Model comparison")

        comparison_data = pd.DataFrame(
            metrics["baseline_comparison"]
        ).set_index("model")

        st.bar_chart(
            comparison_data[["accuracy", "macro_f1"]]
        )

        st.caption(
            "Macro F1-score is emphasised because the "
            "sentiment classes are imbalanced."
        )

    except httpx.HTTPError:
        st.error(
            "The analytics API is unavailable. Start the "
            "FastAPI server and try again."
        )