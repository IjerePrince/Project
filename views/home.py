import streamlit as st

st.title("🏦 AI Banking Customer Support System")

# ---------------- SAFE ROLE HANDLING ----------------
role = st.session_state.get("user_role", "guest")

if role != "guest":
    role_title = role.capitalize()
    st.write(f"Welcome to your dashboard, logged in as: **{role_title}**.")
else:
    st.write("Welcome! Please log in to access full features.")

st.write("Select a quick action below or use the sidebar navigation menu.")

st.markdown("---")

# Changed from 3 columns to 2 columns
col1, col2 = st.columns(2)

# ---------------- CHATBOT ----------------
with col1:
    st.subheader("Need Help?")
    if st.button("💬 Go to Chatbot", use_container_width=True):
        try:
            st.switch_page("views/chatbot.py")
        except Exception:
            st.error("Navigation error: Chatbot page not found")

# ---------------- REPORT SCAM ----------------
with col2:
    st.subheader("Security Center")
    if st.button("🚨 Report a Scam", use_container_width=True):
        try:
            st.switch_page("views/report_scam.py")
        except Exception:
            st.error("Navigation error: Report page not found")