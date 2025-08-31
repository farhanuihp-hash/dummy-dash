import pandas as pd
import streamlit as st

# Load Excel or JSON
df = pd.read_excel("pitchdeck_summaries.xlsx")

st.set_page_config(page_title="UIHP PitchDeck Dashboard", layout="wide")

st.title("🚀 UIHP PitchDeck Dashboard")

# Search bar
query = st.text_input("Search by keyword (team, strengths, weaknesses):")

# Filtered dataframe
if query:
    mask = df.apply(lambda row: row.astype(str).str.contains(query, case=False).any(), axis=1)
    filtered_df = df[mask]
else:
    filtered_df = df

# Show table
st.dataframe(filtered_df, use_container_width=True)

# Select a team for detailed view
team = st.selectbox("Choose a team for details:", filtered_df["team_name"].unique())

team_data = filtered_df[filtered_df["team_name"] == team].iloc[0]
st.subheader(f"📊 {team_data['team_name']}")
st.write("**Summary:**", team_data["summary"])
st.write("**Strengths:**", team_data["strengths"])
st.write("**Weaknesses:**", team_data["weaknesses"])
