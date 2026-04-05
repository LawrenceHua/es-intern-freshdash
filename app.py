"""
FreshDash - Store Analytics Dashboard

TODO: Build the main dashboard page.
This is the home page that store managers see first.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="FreshDash - Store Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("FreshDash — Store Analytics")
st.markdown("*Real-time freshness monitoring and waste tracking*")

# --- Load Data ---
@st.cache_data
def load_data():
    """Load the store data. Run generate_store_data.py first!"""
    try:
        df = pd.read_csv("data/sample_store_data.csv")
        df['date'] = pd.to_datetime(df['date'])
        return df
    except FileNotFoundError:
        st.error("No data found! Run: `python3 data/generate_store_data.py`")
        return pd.DataFrame()

df = load_data()

if not df.empty:
    # --- Sidebar Filters ---
    st.sidebar.header("Filters")
    departments = st.sidebar.multiselect(
        "Department", df['department'].unique(), default=df['department'].unique()
    )
    date_range = st.sidebar.date_input(
        "Date Range",
        value=(df['date'].min(), df['date'].max())
    )

    # Filter data
    filtered = df[
        (df['department'].isin(departments)) &
        (df['date'] >= pd.Timestamp(date_range[0])) &
        (df['date'] <= pd.Timestamp(date_range[1]))
    ]

    # --- KPI Row ---
    st.header("Overview")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        total_items = filtered['item'].nunique()
        st.metric("Active Products", total_items)

    with col2:
        # TODO: Calculate waste rate
        waste_rate = 0  # YOUR CODE HERE
        st.metric("Waste Rate", f"{waste_rate:.1f}%", delta="-0.5%", delta_color="inverse")

    with col3:
        # TODO: Calculate average freshness score
        avg_freshness = 0  # YOUR CODE HERE
        st.metric("Avg Freshness Score", f"{avg_freshness:.0f}/100")

    with col4:
        # TODO: Count items needing attention
        alerts = 0  # YOUR CODE HERE
        st.metric("Alerts", alerts, delta="+2", delta_color="inverse")

    st.divider()

    # --- Freshness Over Time ---
    st.header("Freshness Trends")
    # TODO: Create a line chart showing average freshness score over time
    # Hint: Use plotly express: px.line(data, x='date', y='freshness_score', color='department')
    st.info("TODO: Add freshness trend chart here")

    # --- Department Breakdown ---
    st.header("Department Performance")
    # TODO: Create a bar chart comparing departments
    # Metrics: avg freshness, waste rate, revenue
    st.info("TODO: Add department comparison chart here")

    # --- Recent Alerts ---
    st.header("Recent Alerts")
    # TODO: Show a table of items with low freshness scores
    st.info("TODO: Add alerts table here")

else:
    st.warning("Generate sample data first: `python3 data/generate_store_data.py`")
