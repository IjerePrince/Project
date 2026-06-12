import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="AI Banking Assistant",
    page_icon="🏦",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "user" not in st.session_state:
    st.session_state.user = None


# ---------------- LOGIN / REGISTER ----------------
if st.session_state.user is None:

    st.title("🏦 AI Banking Customer Support System")
    st.subheader("Welcome! Please log in or register to continue.")

    login_type = st.radio("Select your login type:", ["Customer Access", "Admin Access"])

    if login_type == "Customer Access":

        mode = st.radio("Choose Action:", ["Login", "Register"], horizontal=True)

        username = st.text_input("Username").strip()
        password = st.text_input("Password", type="password").strip()

        if st.button("Submit", use_container_width=True):

            if mode == "Login":
                res = requests.post(
                    f"{API_URL}/api/login",
                    json={"username": username, "password": password}
                )

                if res.status_code == 200:
                    st.session_state.user = res.json()
                    st.rerun()
                else:
                    st.error(res.json().get("detail", "Login failed"))

            else:
                # FIXED: Added params={"role": "customer"} to satisfy backend query validation
                res = requests.post(
                    f"{API_URL}/api/register",
                    json={"username": username, "password": password},
                    params={"role": "customer"}
                )

                if res.status_code == 200:
                    st.success("Account created. Please login.")
                else:
                    st.error(res.json().get("detail", "Registration failed"))


    else:

        st.info("Admin accounts are managed via backend system.")

        username = st.text_input("Admin Username").strip()
        password = st.text_input("Admin Password", type="password").strip()

        if st.button("Admin Login", use_container_width=True):

            res = requests.post(
                f"{API_URL}/api/login",
                json={"username": username, "password": password}
            )

            if res.status_code == 200:
                data = res.json()

                if data.get("role") != "admin":
                    st.error("Access denied: Not an admin account")
                else:
                    st.session_state.user = data
                    st.rerun()

            else:
                st.error("Invalid credentials")


# ---------------- LOGGED IN STATE ----------------
else:

    user = st.session_state.user

    st.sidebar.success(f"Logged in as: {user['username']}")
    st.sidebar.info(f"Role: {user['role']}")

    if st.sidebar.button("Log Out"):
        st.session_state.user = None
        st.rerun()

    # ---------------- NAVIGATION ----------------
    home_page = st.Page("views/home.py", title="Home", icon="🏠", default=True)
    chatbot_page = st.Page("views/chatbot.py", title="Chatbot", icon="💬")
    report_page = st.Page("views/report_scam.py", title="Report Scam", icon="🚨")
    verify_page = st.Page("views/verify_media.py", title="Verify Media", icon="🔍")
    dashboard_page = st.Page("views/dashboard.py", title="Fraud Dashboard", icon="📊")

    if user["role"] == "admin":
        pg = st.navigation([
            home_page,
            chatbot_page,
            report_page,
            verify_page,
            dashboard_page
        ])
    else:
        pg = st.navigation([
            home_page,
            chatbot_page,
            report_page,
            verify_page
        ])

    pg.run()
