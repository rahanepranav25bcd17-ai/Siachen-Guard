import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Title and Description
st.title("🇮🇳 Siachen-Guard: Soldier Monitoring System")
st.write("Real-time monitoring of soldier vitals in high-altitude warfare.")

# 2. Load Data
# We use a special command so the website doesn't crash reloading data constantly
@st.cache_data
def load_data():
    return pd.read_csv('soldier_data.csv')

try:
    data = load_data()
    
    # Show the raw data if the user checks a box
    if st.checkbox('Show Raw Data'):
        st.write(data)

    # 3. Create the Dashboard
    st.subheader("Live Vitals Dashboard")

    # Chart 1: Heart Rate
    st.line_chart(data.set_index('Time')['Heart_Rate'])
    
    # Chart 2: Body Temp
    st.line_chart(data.set_index('Time')['Body_Temp'])

    # 4. Critical Alerts Section
    st.subheader("⚠️ Critical Alert Log")
    
    for index, row in data.iterrows():
        if row['Body_Temp'] < 35:
            st.error(f"Time {row['Time']}: HYPOTHERMIA DETECTED (Temp: {row['Body_Temp']}°C)")
        elif row['Heart_Rate'] < 50:
            st.warning(f"Time {row['Time']}: Low Heart Rate ({row['Heart_Rate']} bpm)")
        elif row['Heart_Rate'] > 140:
            st.warning(f"Time {row['Time']}: High Heart Rate ({row['Heart_Rate']} bpm)")

except FileNotFoundError:
    st.error("Error: 'soldier_data.csv' not found. Please upload it to the repository.")