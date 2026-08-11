import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# -----------------------------
# Load API key
# -----------------------------

env_path = r"C:\Users\MOHAN\AI-Study-Assistant\.env"

load_dotenv(dotenv_path=env_path)

gemini_api_key = os.getenv("GEMINI_API_KEY")

# -----------------------------
# Check API key
# -----------------------------

if not gemini_api_key:
    st.error("Gemini API key was not found.")
    st.stop()

# -----------------------------
# Create Gemini client
# -----------------------------

client = genai.Client(
    api_key=gemini_api_key
)

# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="AI Study Assistant",
    page_icon="🤖"
)

# -----------------------------
# Application title
# -----------------------------

st.title("🤖 AI Study Assistant")

st.write(
    "Enter any topic and AI will generate "
    "study material for you."
)

# -----------------------------
# User input
# -----------------------------

topic = st.text_input(
    "Enter a topic you want to learn:",
    placeholder="Example: Machine Learning"
)

# -----------------------------
# Difficulty level
# -----------------------------

level = st.selectbox(
    "Choose your level:",
    ["Beginner", "Intermediate", "Advanced"]
)

# -----------------------------
# Generate button
# -----------------------------

if st.button("🚀 Generate Study Material"):

    if topic.strip() == "":
        st.warning("Please enter a topic.")

    else:

        prompt = f"""
        You are a helpful AI tutor.

        Topic: {topic}

        Student Level: {level}

        Create beginner-friendly study material.

        Include:

        1. Simple explanation
        2. Five key points
        3. One real-world example
        4. Three practice questions

        Use simple and clear language.
        """

        # Ask Gemini
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        # Display result
        st.subheader("📚 Study Material")

        st.write(response.text)