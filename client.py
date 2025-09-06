import requests
import streamlit as st

def get_groq_response(input_text, language):
    json_body = {
        "input": {
            "text": input_text,
            "language": language
        }
    }

    response = requests.post(
        "http://127.0.0.1:8000/chain/invoke",
        json=json_body
    )
    return response.json()

## Streamlit app
st.title("🌍 LLM Translator (Groq + LangChain + LangSmith)")

# Text input
input_text = st.text_input("Enter the text you want to translate:")

# Dropdown with at least 10 languages
languages = [
    "French",
    "Spanish",
    "German",
    "Italian",
    "Portuguese",
    "Russian",
    "Chinese",
    "Japanese",
    "Korean",
    "Arabic"
]

language = st.selectbox("Select the target language:", languages)

# Handle input + translation
if input_text and language:
    response = get_groq_response(input_text, language)
    st.write(f"**{language} Translation:**", response.get("output"))
