import streamlit as st
import openai
import os

# Set your OpenAI API key directly
openai.api_key = ""  # Replace with your actual key

# App title
st.set_page_config(page_title="AI Career Decision Helper")
st.title(" AI-Powered Career Decision Maker")
st.markdown("Let AI help you discover the best career paths based on your profile.")

# Input form
with st.form("career_form"):
    gender = st.selectbox("👤 What is your gender?", ["Male", "Female", "Other"])
    education = st.text_input(" Your last completed education")
    interest = st.text_area(" What are your interests?")
    skills = st.text_area(" What skills do you have?")
    personality = st.selectbox("Your personality type", ["Introvert", "Extrovert", "Ambivert"])

    submitted = st.form_submit_button("🔍 Get Career Suggestions")

# Generate suggestions
if submitted:
    with st.spinner("Thinking..."):
        prompt = (
            f"You are a professional career counselor. Suggest the best 3 career paths for the following person:\n\n"
            f"Gender: {gender}\n"
            f"Education: {education}\n"
            f"Interests: {interest}\n"
            f"Skills: {skills}\n"
            f"Personality: {personality}\n\n"
            f"Give 3 detailed career suggestions with reasons in a friendly and motivating tone."
        )

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
                max_tokens=500
            )

            result = response.choices[0].message.content
            st.success("Here are your personalized career suggestions:")
            st.markdown(result)

        except Exception as e:
            st.error(f"❌ Something went wrong:\n\n{e}")
