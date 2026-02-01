import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Streamlit Demo",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional light theme styling
st.markdown("""
<style>
    /* Main background */
    .stApp {
        background-color: #ffffff;
    }

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: #f8f9fa;
        border-right: 1px solid #e9ecef;
    }

    /* Headers */
    h1, h2, h3 {
        color: #1a1a2e;
        font-weight: 600;
    }

    /* Cards/containers */
    [data-testid="stMetric"] {
        background-color: #f8f9fa;
        border: 1px solid #e9ecef;
        border-radius: 8px;
        padding: 16px;
    }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #f8f9fa;
        padding: 8px;
        border-radius: 8px;
    }

    .stTabs [data-baseweb="tab"] {
        background-color: transparent;
        color: #495057;
        border-radius: 6px;
        padding: 8px 16px;
    }

    .stTabs [aria-selected="true"] {
        background-color: #ffffff;
        box-shadow: 0 1px 3px rgba(0,0,0,0.1);
    }

    /* Buttons */
    .stButton > button {
        background-color: #0066cc;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 8px 24px;
        font-weight: 500;
    }

    .stButton > button:hover {
        background-color: #0052a3;
    }

    /* Input fields */
    .stTextInput > div > div > input,
    .stNumberInput > div > div > input,
    .stTextArea > div > div > textarea {
        border: 1px solid #dee2e6;
        border-radius: 6px;
    }

    /* DataFrame */
    .stDataFrame {
        border: 1px solid #e9ecef;
        border-radius: 8px;
    }

    /* Divider */
    hr {
        border-color: #e9ecef;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.title("📊 Analytics Dashboard")
st.markdown("Interactive data visualization and mapping demo")

# Sidebar
st.sidebar.header("Settings")
name = st.sidebar.text_input("Your name", "Guest")

st.sidebar.markdown("---")
st.sidebar.subheader("Map Settings")
map_style = st.sidebar.selectbox(
    "Map region",
    ["San Francisco", "New York", "London", "Tokyo"]
)

map_coords = {
    "San Francisco": (37.76, -122.4),
    "New York": (40.71, -74.00),
    "London": (51.51, -0.13),
    "Tokyo": (35.68, 139.69)
}

st.sidebar.markdown("---")
st.sidebar.info(f"Welcome, **{name}**")

# Main content in tabs
tab1, tab2, tab3, tab4 = st.tabs(["📈 Dashboard", "🗺️ Map", "🎛️ Widgets", "📝 Forms"])

with tab1:
    st.header("Key Metrics")

    # Metrics row
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Users", "12,450", "+8.2%")
    with col2:
        st.metric("Revenue", "$48,250", "+12.5%")
    with col3:
        st.metric("Orders", "1,847", "+3.1%")
    with col4:
        st.metric("Conversion", "3.24%", "-0.4%")

    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales by Category")
        df = pd.DataFrame({
            "Category": ["Electronics", "Clothing", "Home", "Sports", "Books"],
            "Sales": [4200, 3100, 2800, 1900, 1250],
            "Growth": [0.12, 0.08, -0.03, 0.15, 0.02]
        })
        st.dataframe(df, use_container_width=True, hide_index=True)

    with col2:
        st.subheader("Sales Trend")
        st.bar_chart(df.set_index("Category")["Sales"], color="#0066cc")

    st.subheader("Weekly Performance")
    chart_data = pd.DataFrame(
        np.cumsum(np.random.randn(30, 3) * 10, axis=0) + 100,
        columns=["Product A", "Product B", "Product C"]
    )
    st.line_chart(chart_data, color=["#0066cc", "#28a745", "#6c757d"])

with tab2:
    st.header("Location Data")

    col1, col2 = st.columns([2, 1])

    with col1:
        # Generate random points around selected city
        lat, lon = map_coords[map_style]

        num_points = st.slider("Number of data points", 50, 500, 200)

        map_data = pd.DataFrame({
            "lat": np.random.normal(lat, 0.05, num_points),
            "lon": np.random.normal(lon, 0.05, num_points),
            "size": np.random.randint(10, 100, num_points)
        })

        st.map(map_data, size="size", color="#0066cc")

    with col2:
        st.subheader("Location Stats")
        st.metric("Data Points", f"{num_points:,}")
        st.metric("Region", map_style)
        st.metric("Latitude", f"{lat:.2f}")
        st.metric("Longitude", f"{lon:.2f}")

        st.markdown("---")

        st.subheader("Top Locations")
        top_locations = pd.DataFrame({
            "Area": ["Downtown", "Midtown", "Harbor", "Airport", "Suburbs"],
            "Count": np.random.randint(20, 80, 5)
        })
        st.dataframe(top_locations, use_container_width=True, hide_index=True)

with tab3:
    st.header("Interactive Controls")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Input Controls")

        slider_val = st.slider("Budget allocation (%)", 0, 100, 50)
        st.progress(slider_val / 100)

        number = st.number_input("Target value", min_value=0, max_value=10000, value=5000, step=100)

        date_range = st.date_input("Date range", value=[])

    with col2:
        st.subheader("Selection Controls")

        option = st.selectbox("Department", ["Sales", "Marketing", "Engineering", "Support"])

        multi = st.multiselect(
            "Select regions",
            ["North America", "Europe", "Asia Pacific", "Latin America"],
            default=["North America"]
        )

        priority = st.radio("Priority", ["Low", "Medium", "High"], horizontal=True)

        toggle = st.toggle("Enable notifications")
        if toggle:
            st.success("Notifications enabled")

with tab4:
    st.header("Contact Form")

    col1, col2 = st.columns([2, 1])

    with col1:
        with st.form("contact_form"):
            st.subheader("Send us a message")

            form_col1, form_col2 = st.columns(2)
            with form_col1:
                feedback_name = st.text_input("Name")
            with form_col2:
                feedback_email = st.text_input("Email")

            subject = st.selectbox("Subject", ["General Inquiry", "Support", "Feedback", "Partnership"])
            feedback_text = st.text_area("Message", height=150)

            col_btn1, col_btn2 = st.columns([1, 4])
            with col_btn1:
                submitted = st.form_submit_button("Submit", use_container_width=True)

            if submitted and feedback_name and feedback_email:
                st.success(f"Thank you, {feedback_name}! We'll respond within 24 hours.")

    with col2:
        st.subheader("Contact Info")
        st.markdown("""
        **Email**
        support@example.com

        **Phone**
        +1 (555) 123-4567

        **Hours**
        Mon-Fri: 9AM - 6PM EST
        """)

# Footer
st.markdown("---")
col1, col2, col3 = st.columns(3)
with col2:
    st.markdown(
        "<p style='text-align: center; color: #6c757d;'>Built with Streamlit • Demo Application</p>",
        unsafe_allow_html=True
    )
