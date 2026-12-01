import hmac

import streamlit as st


DEMO_USERNAME = "demo_user"
DEMO_PASSWORD = "demo123"


def require_demo_login() -> bool:
    """Require local demonstration credentials."""

    if st.session_state.get("authenticated", False):
        return True

    st.title("Sentiment Analytics Dashboard")
    st.write("Sign in to access the demonstration dashboard.")

    username = st.text_input("Username")
    password = st.text_input(
        "Password",
        type="password",
    )

    if st.button("Sign in", type="primary"):
        username_matches = hmac.compare_digest(
            username,
            DEMO_USERNAME,
        )
        password_matches = hmac.compare_digest(
            password,
            DEMO_PASSWORD,
        )

        if username_matches and password_matches:
            st.session_state["authenticated"] = True
            st.session_state["username"] = username
            st.rerun()

        st.error("Invalid demonstration credentials.")

    st.caption(
        "This is a local demonstration sign-in flow. "
        "It does not store user accounts or passwords."
    )

    return False


def render_user_sidebar() -> None:
    """Render the signed-in user details and sign-out action."""

    with st.sidebar:
        st.write(
            f"Signed in as: "
            f"{st.session_state['username']}"
        )

        if st.button("Sign out"):
            st.session_state.clear()
            st.rerun()