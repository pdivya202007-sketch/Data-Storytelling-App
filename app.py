import streamlit as st
import pandas as pd
import plotly.express as px

# Title
st.title("IPL Data Storytelling")

# Load Data
df = pd.read_csv("ipl.csv")

# Dataset Introduction
st.header("Dataset Introduction")
st.write("This dataset contains IPL players, teams and bid amounts.")

# EDA
st.header("EDA")
st.write(df.head())
st.write(df.describe())

# Visualization
st.header("Visualization")

fig = px.bar(df, x="Player", y="Bid")
st.plotly_chart(fig)

# Insights
st.header("Insights")
st.write("Virat Kohli has the highest bid. I love RCB")
st.write("RCB and MI have multiple players in the dataset.")

# Conclusion
st.header("Conclusion")
st.write("RCB recieving heighest bid.")