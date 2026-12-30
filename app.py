import streamlit as st

st.title("BMI Calculator")

wt = st.number_input("Enter weight in kg:", min_value=0, step=1)
ht = st.number_input("Enter height in cm:", min_value=0, step=1)
age = st.number_input("Enter age:", min_value=0, step=1)
gender = st.selectbox("Enter gender:", ["Male", "Female"])
name = st.text_input("Enter name:")

from openai import OpenAI

client = OpenAI(
        api_key = st.secrets["NVIDIA_API_KEY"],
        base_url = "https://integrate.api.nvidia.com/v1"
        )


if st.button("Calculate BMI"):
    bmi = round(wt / (ht/100)**2,2)
    st.write(f"{name}, with your weight {wt} and height {ht}, your BMI is:{bmi}")


prompt = f"With the following BMI {bmi} of {name} who's gender is {gender} and age is {age} , analyze as an nutritonist expert and give your analysis in less than 100 words"

response = client.chat.completions.create(
    model = "nvidia/nemotron-3.5-super-vl-120b-a12b",
    messages =[
        {"role":"user", "content": prompt}
    ]
)

st.write(response.choices[0].message.content)
