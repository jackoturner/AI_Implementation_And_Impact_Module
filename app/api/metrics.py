FINAL_MODEL_METRICS = {
    "model_name": "Tuned Linear SVM",
    "accuracy": 0.8299,
    "macro_f1": 0.6261,
    "class_f1_scores": {
        "negative": 0.6173,
        "neutral": 0.3429,
        "positive": 0.9182,
    },
    "test_set_support": {
        "negative": 2193,
        "neutral": 1965,
        "positive": 15842,
    },
    "baseline_comparison": [
        {
            "model": "Multinomial Naive Bayes",
            "accuracy": 0.8185,
            "macro_f1": 0.4652,
        },
        {
            "model": "Logistic Regression",
            "accuracy": 0.7671,
            "macro_f1": 0.6091,
        },
        {
            "model": "Tuned Linear SVM",
            "accuracy": 0.8299,
            "macro_f1": 0.6261,
        },
    ],
}