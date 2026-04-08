import streamlit as st

# 1. Add a professional title
st.title("⚖️ BMI Health Calculator")
st.write("Enter your details below to calculate your Body Mass Index.")

# 2. Swap input() for st.number_input()
# We add min_value=0.1 so the app doesn't crash with a zero height
weight = st.number_input("Enter your weight in kilograms:", min_value=1.0, value=70.0)
height = st.number_input("Enter your height in metres:", min_value=0.5, value=1.7)

# 3. Your math stays exactly the same!
bmi = weight / (height ** 2)

# 4. Swap print() for st.write() or st.metric()
st.divider()
st.metric(label="Your BMI", value=f"{bmi:.1f}")

# 5. Use Streamlit "Status" boxes for the categories to add color
if bmi < 18.5:
    st.info("Category: Underweight")
elif bmi < 25:
    st.success("Category: Normal weight")
elif bmi < 30:
    st.warning("Category: Overweight")
elif bmi < 35:
    st.error("Category: Obesity Class 1")
elif bmi < 40:
    st.error("Category: Obesity Class 2")
else:
    st.error("Category: Obesity Class 3")
