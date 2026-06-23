import streamlit as st

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚕️",
    layout="centered"
)
st.title("⚕️ Body Mass Index Calculator")

name = st.text_input("Enter Your Name")

weight = st.number_input(
    "Weight (kg)",
    min_value=1.0
)

height_cm = st.number_input(
    "Height (cm)",
    min_value=50.0
)

if st.button("Calculate"):

    height_m = height_cm / 100

    bmi = weight / (height_m ** 2)

    st.subheader(f"{name}'s BMI: {bmi:.2f}")

    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    st.write(f"Category: **{category}**")

    st.progress(min(int(bmi), 100))