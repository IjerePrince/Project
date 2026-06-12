import streamlit as st
from api_client import safe_post

st.title("🚨 Report Scam")

user = st.session_state.get("user")

if not user:
    st.warning("Login required")
    st.stop()

media = st.selectbox("Media Type", ["phone", "sms", "email", "website"])
identity = st.text_input("Sender Identity")
message = st.text_area("Message")

if st.button("Submit Report"):

    if not identity or not message:
        st.error("All fields required")
        st.stop()

    # 🟢 Paste this updated block right here:
    data = safe_post("/api/report", {
        "user_id": user.get("id"),  # Will now send a real ID if logged in!
        "media_type": media,
        "sender_identity": identity,
        "message_content": message
    })


    if "error" in data:
        st.error(data["error"])
        st.text(data.get("detail"))
        st.stop()

    st.success("Report submitted")
    st.metric("Risk Score", data.get("score", 0))
    st.metric("Risk Level", data.get("level", "Unknown"))