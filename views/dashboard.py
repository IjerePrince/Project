import streamlit as st
import pandas as pd
import plotly.express as px
from api_client import safe_get

# 🎨 Custom CSS for a professional, clean grid UI
st.markdown("""
    <style>
    /* Styling for metric cards */
    .dashboard-card {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        padding: 24px;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.02);
        text-align: center;
        margin-bottom: 16px;
    }
    .card-title {
        font-size: 13px;
        color: #6c757d;
        text-transform: uppercase;
        font-weight: 700;
        letter-spacing: 0.8px;
    }
    .card-value {
        font-size: 32px;
        color: #1e3a8a;
        font-weight: 700;
        margin-top: 8px;
    }

    /* Dark mode adjustments using theme variables */
    @media (prefers-color-scheme: dark) {
        .dashboard-card {
            background-color: #1e293b;
            border: 1px solid #334155;
        }
        .card-title {
            color: #94a3b8;
        }
        .card-value {
            color: #f8fafc;
        }
    }
    </style>
""", unsafe_allow_html=True)

# --- Header ---
st.title("📊 Executive Command Dashboard")
st.caption("Real-time operational telemetry, user statistics, and risk distribution analysis.")
st.write("---")

# --- Access Control Checks ---
user = st.session_state.get("user")

if not user:
    st.warning("🔒 Login required to view this interface.")
    st.stop()

if user.get("role") != "admin":
    st.error("🚫 Access Denied: Admin privileges required.")
    st.stop()

# --- API Data Fetching ---
data = safe_get("/api/admin/metrics", params={"role": "admin"})

# Handle errors safely
if not data or "error" in data:
    st.error(data.get("error", "Failed to load system metrics."))
    with st.expander("Technical Error Details"):
        st.text(data.get("detail", "No auxiliary details returned from backend."))
    st.stop()

# =====================================================================
# 1. HIGH-LEVEL KPI METRIC GRID
# =====================================================================
col1, col2 = st.columns(2, gap="medium")

with col1:
    st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-title">👥 Total Active Users</div>
            <div class="card-value">{data.get("users", 0)}</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="dashboard-card">
            <div class="card-title">🚨 System Incident Reports</div>
            <div class="card-value">{data.get("reports", 0)}</div>
        </div>
    """, unsafe_allow_html=True)

st.write("##")

# =====================================================================
# 2. RISK DISTRIBUTION & PLOTLY VISUALIZATION
# =====================================================================
st.subheader("⚠️ Threat Risk Distribution")

risk_data = data.get("risk")

if risk_data:
    # Normalize risk data structures into a unified DataFrame format
    if isinstance(risk_data, dict):
        chart_data = pd.DataFrame(list(risk_data.items()), columns=["Risk Level", "Count"])
    elif isinstance(risk_data, list):
        chart_data = pd.DataFrame(risk_data)
        if len(chart_data.columns) >= 2:
            chart_data.columns = ["Risk Level", "Count"]
        else:
            chart_data = chart_data.rename(columns={chart_data.columns: "Count"}).reset_index(names="Risk Level")
    else:
        chart_data = None

    if chart_data is not None and not chart_data.empty:
        # Create a clean 2-column breakdown: Plotly chart on left, structured table on right
        layout_left, layout_right = st.columns(gap = "large")

        with layout_left:
            # Create interactive, customized Plotly bar chart
            fig = px.bar(
                chart_data,
                x="Risk Level",
                y="Count",
                color="Risk Level",
                # Map specific security semantic colors to your risk categories
                color_discrete_map={
                    "High": "#ef4444",  # Crimson Red
                    "Medium": "#f59e0b",  # Amber Yellow
                    "Low": "#10b981",  # Emerald Green
                },
                text_auto=True  # Shows data labels on top of bars automatically
            )

            # Clean layout tailoring for a sleek, borderless modern look
            fig.update_layout(
                showlegend=False,
                margin=dict(l=10, r=10, t=10, b=10),
                height=320,
                xaxis_title=None,
                yaxis_title="Total Logs Flashed",
                paper_bgcolor="rgba(0,0,0,0)",  # Transparent background
                plot_bgcolor="rgba(0,0,0,0)"
            )

            # Customize grid lines for clean aesthetic appearance
            fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor='rgba(128,128,128,0.2)')

            # Render the Plotly chart component smoothly without extra toolbar clutter
            st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

        with layout_right:
            st.markdown("<p style='font-size: 14px; font-weight: 600; color: #6c757d;'>Analytical Log View</p>",
                        unsafe_allow_html=True)
            # Render data inside an optimized, interactive table grid
            st.dataframe(
                chart_data.set_index("Risk Level"),
                use_container_width=True,
                column_config={
                    "Count": st.column_config.NumberColumn(
                        "Total Flags",
                        help="The precise count recorded across active nodes.",
                        format="%d 🛡️"
                    )
                }
            )
    else:
        st.info("Risk distribution data structure is empty.")
else:
    st.info("No active risk distribution data available in this cycle.")