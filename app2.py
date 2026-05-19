import streamlit as st
import pickle
import numpy as np

st.title("Streamlit Exercises")

tab1, tab2 = st.tabs(["BMI Calculator", "Iris Flower Classifier"])

# Exercise 1
with tab1:
    st.header("BMI Calculator")

    weight = st.number_input("Enter your weight (kg)", min_value=0.0, step=0.5)
    height = st.number_input("Enter your height (m)", min_value=0.0, step=0.01)

    if st.button("Calculate BMI"):
        if height > 0:
            bmi = weight / (height ** 2)
            st.write(f"Your BMI is: {bmi:.2f}")

            if bmi < 18.5:
                st.warning("You are underweight")
            elif bmi < 25:
                st.success("You have a normal weight")
            elif bmi < 30:
                st.warning("You are overweight")
            else:
                st.error("You are obese")
        else:
            st.error("Height must be greater than 0")

    st.subheader("BMI Categories:")
    st.write("- Underweight: < 18.5")
    st.write("- Normal weight: 18.5 - 24.9")
    st.write("- Overweight: 25 - 29.9")
    st.write("- Obese: ≥ 30")


# Exercise 2
with tab2:
    st.header("Iris Flower Classifier")

    with open("iris_model.pickle", "rb") as file:
        model = pickle.load(file)

    sepal_length = st.number_input("Sepal length (cm)", min_value=0.0, step=0.1)
    sepal_width = st.number_input("Sepal width (cm)", min_value=0.0, step=0.1)
    petal_length = st.number_input("Petal length (cm)", min_value=0.0, step=0.1)
    petal_width = st.number_input("Petal width (cm)", min_value=0.0, step=0.1)

    if st.button("Predict Species"):
        features = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
        prediction = model.predict(features)

        st.success(f"The predicted Iris species is: {prediction[0]}")