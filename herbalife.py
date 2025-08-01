import streamlit as st
import pandas as pd
import datetime

# Title and introduction
st.set_page_config(page_title="Herbalife Calorie Calculator", layout="centered")
st.title("Herbalife Daily Calorie & Health Tracker")
st.markdown("""
This app helps you calculate your **BMI**, **BMR**, and **TDEE** to understand your daily calorie needs. 
Use it to manage your diet and choose the right Herbalife plan for your goals.
""")

with st.expander("📘 What are BMI, BMR, and TDEE?"):
    st.markdown("""
    - **BMI (Body Mass Index)**: Measures body fat based on height and weight.
    - **BMR (Basal Metabolic Rate)**: Calories your body needs at rest.
    - **TDEE (Total Daily Energy Expenditure)**: Calories needed based on your activity level.
    """)

# Input form
st.subheader("🔍 Enter Your Details")
with st.form("calorie_form"):
    name = st.text_input("Name (Optional)")
    gender = st.selectbox("Gender", ["Male", "Female"])
    age = st.number_input("Age", min_value=10, max_value=100, step=1)
    weight = st.number_input("Weight (kg)", min_value=30.0)
    height = st.number_input("Height (cm)", min_value=100.0)
    activity = st.selectbox("Activity Level", [
        "Sedentary",
        "Lightly active",
        "Moderately active",
        "Very active",
        "Super active"
    ])
    goal = st.selectbox("Goal", ["Maintain", "Lose Weight", "Gain Weight"])
    submitted = st.form_submit_button("Calculate")

if submitted:
    # Calculations
    bmi = weight / ((height / 100) ** 2)
    if gender == "Male":
        bmr = 10 * weight + 6.25 * height - 5 * age + 5
    else:
        bmr = 10 * weight + 6.25 * height - 5 * age - 161

    activity_factor = {
        "Sedentary": 1.2,
        "Lightly active": 1.375,
        "Moderately active": 1.55,
        "Very active": 1.725,
        "Super active": 1.9
    }[activity]

    tdee = bmr * activity_factor
    if goal == "Lose Weight":
        recommended = tdee - 500
    elif goal == "Gain Weight":
        recommended = tdee + 500
    else:
        recommended = tdee

    # BMI Category
    if bmi < 18.5:
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else:
        category = "Obese"

    # Output results
    st.subheader("📊 Your Results")
    st.success(f"BMI: {bmi:.2f} ({category})")
    st.info(f"BMR: {bmr:.0f} kcal/day")
    st.info(f"TDEE: {tdee:.0f} kcal/day")
    st.success(f"Recommended Daily Calories to {goal}: {recommended:.0f} kcal")

    st.subheader("💡 Suggested Herbalife Plan")
    if goal == "Lose Weight":
        st.markdown("- Formula 1 Shake (Meal Replacement)\n- Herbal Tea Concentrate\n- Aloe Concentrate")
    elif goal == "Gain Weight":
        st.markdown("- Formula 1 Shake + Protein Powder\n- Personalized Protein Powder\n- Healthy snacks")
    else:
        st.markdown("- Maintain with Formula 1 Shake\n- Multivitamins\n- Balanced meals")

    # Save to Google Sheet (placeholder for future)
    # Can add gspread API integration later if needed

    # Save to CSV (optional local tracking)
    result = {
        "Date": datetime.date.today(),
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Weight": weight,
        "Height": height,
        "Activity": activity,
        "Goal": goal,
        "BMI": round(bmi, 2),
        "BMR": round(bmr),
        "TDEE": round(tdee),
        "Recommended Calories": round(recommended),
        "BMI Category": category
    }
    df = pd.DataFrame([result])
    df.to_csv("user_calorie_data.csv", mode="a", index=False, header=False)
    st.success("✅ Your data has been saved!")
