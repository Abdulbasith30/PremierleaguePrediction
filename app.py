import streamlit as st
import pandas as pd
from pl_2025_26_prediction import predict_table

st.set_page_config(
    page_title="Premier League 2025/26 Predictor",
    layout="wide"
)
st.write("""
<style>
:root {
    --primary-color: #1a73e8;
    --background-color: #ffffff;
    --secondary-background-color: #f0f2f6;
    --text-color: #000000;
}
</style>
""", unsafe_allow_html=True)

st.title("⚽ Premier League 2025/26 Predictor")
st.caption("Machine Learning model using Random Forest trained on previous PL seasons.")

st.write("Click the button below to generate predictions.")

if st.button("Run Prediction Model"):
    with st.spinner("Training model and generating predictions..."):
        df = predict_table().copy()

    df["expected_position"] = df["expected_position"].round(2)

    st.subheader("📊 Predicted League Table")
    st.dataframe(df, use_container_width=True)

    st.subheader("📉 Expected Finish (Lower = Better)")
    st.bar_chart(df.set_index("team")["expected_position"])

    st.subheader("🔍 Team Details")
    team = st.selectbox("Select a team", df["team"])

    row = df[df["team"] == team].iloc[0]
    st.write(f"### {team}")
    st.write(f"**Predicted Rank:** {int(row['predicted_rank'])}")
    st.write(f"**Expected Position:** {row['expected_position']:.2f}")
else:
    st.info("Press the button above to run the prediction model.")
