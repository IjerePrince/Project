import streamlit as st
from api_client import safe_post

st.title("💬 Chatbot")

if "chat" not in st.session_state:
    st.session_state.chat = []

for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user = st.session_state.get("user")

if not user:
    st.warning("Login required")
    st.stop()

prompt = st.chat_input("Ask something")

if prompt:
    st.session_state.chat.append({"role": "user", "content": prompt})

    res = safe_post("/api/chat", {"message": prompt})

    reply = res.get("reply") or res.get("error", "No response")

    st.session_state.chat.append({
        "role": "assistant",
        "content": reply
    })

    st.rerun()