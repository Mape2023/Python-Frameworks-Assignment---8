import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Page Title & Description
# -----------------------------
st.title("Simple Streamlit App")
st.write("""
This is a basic Streamlit application that demonstrates:
- A clean layout  
- Interactive widgets  
- Data preview  
- A simple visualization  
""")

# -----------------------------
# Sample Data
# -----------------------------
df = pd.DataFrame({
    'Category': ['A','B','C','D','E'],
    'Value': np.random.randint(10, 100, 5)
})

st.subheader("Sample Data")
st.write(df)

# -----------------------------
# Interactive Widgets
# -----------------------------
st.subheader("Interactive Controls")

# Slider
num_points = st.slider("Select number of random points:", 10, 200, 50)

# Dropdown
chart_type = st.selectbox(
    "Choose a chart type",
    ["Line Chart", "Bar Chart"]
)

# Generate random data
data = np.random.randn(num_points).cumsum()

# -----------------------------
# Visualization
# -----------------------------
st.subheader("Visualization")

fig, ax = plt.subplots()

if chart_type == "Line Chart":
    ax.plot(data)
    ax.set_title("Line Chart")
else:
    ax.bar(range(len(data)), data)
    ax.set_title("Bar Chart")

st.pyplot(fig)
