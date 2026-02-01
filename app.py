import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Streamlit Demo",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Streamlit Demo App")
st.markdown("A showcase of Streamlit's core features")

# Sidebar
st.sidebar.header("Settings")
name = st.sidebar.text_input("Your name", "Guest")
theme = st.sidebar.selectbox("Chart theme", ["Default", "Streamlit", "Blues"])

st.sidebar.markdown("---")
st.sidebar.info(f"Welcome, **{name}**!")

# Main content in tabs
tab1, tab2, tab3 = st.tabs(["📊 Data & Charts", "🎛️ Widgets", "📝 Forms"])

with tab1:
    st.header("Interactive Data Visualization")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sample DataFrame")
        df = pd.DataFrame({
            "Category": ["A", "B", "C", "D", "E"],
            "Values": np.random.randint(10, 100, 5),
            "Growth": np.random.uniform(-0.2, 0.3, 5)
        })
        st.dataframe(df, use_container_width=True)

    with col2:
        st.subheader("Bar Chart")
        st.bar_chart(df.set_index("Category")["Values"])

    st.subheader("Line Chart with Random Data")
    chart_data = pd.DataFrame(
        np.random.randn(30, 3),
        columns=["Series A", "Series B", "Series C"]
    )
    st.line_chart(chart_data)

with tab2:
    st.header("Interactive Widgets")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Input Controls")
        slider_val = st.slider("Select a value", 0, 100, 50)
        st.write(f"Slider value: **{slider_val}**")

        number = st.number_input("Enter a number", min_value=0, max_value=1000, value=42)
        st.write(f"Number input: **{number}**")

        date = st.date_input("Pick a date")
        st.write(f"Selected date: **{date}**")

    with col2:
        st.subheader("Selection Controls")
        option = st.selectbox("Choose an option", ["Option 1", "Option 2", "Option 3"])
        st.write(f"Selected: **{option}**")

        multi = st.multiselect("Select multiple", ["Red", "Green", "Blue", "Yellow"], default=["Red"])
        st.write(f"Selected colors: **{', '.join(multi)}**")

        toggle = st.toggle("Enable feature")
        if toggle:
            st.success("Feature enabled!")

with tab3:
    st.header("Form Example")

    with st.form("demo_form"):
        st.write("Submit your feedback")

        feedback_name = st.text_input("Name")
        feedback_email = st.text_input("Email")
        feedback_rating = st.slider("Rating", 1, 5, 3)
        feedback_text = st.text_area("Comments")

        submitted = st.form_submit_button("Submit")

        if submitted:
            st.success(f"Thanks {feedback_name}! Rating: {'⭐' * feedback_rating}")

# Footer
st.markdown("---")
st.markdown("Built with [Streamlit](https://streamlit.io) • Demo App")
