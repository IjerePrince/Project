import streamlit as st
from api_client import safe_post

st.title("🔍 Verify Media")

user = st.session_state.get("user")

if not user:
    st.warning("Login required")
    st.stop()

identity = st.text_input("Enter phone/email/website")

if st.button("Verify"):

    # ✅ CORRECT field name matching your VerifyRequest Pydantic model
    data = safe_post("/api/verify", {
        "identity_to_check": identity
    })

    if "error" in data:
        st.error(data["error"])
        st.text(data.get("detail"))
    else:
        st.info(data.get("result", "No result"))