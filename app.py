import os
from dotenv import load_dotenv
from google import genai
import streamlit as st

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

st.title("RAG Paper Assistant")
st.write("This is a prototype app using the Gemini API.")

user_input = st.text_area(
    "Ask a question",
    "What is retrieval-augmented generation?"
)

if st.button("Generate"):
    if not api_key:
        st.error("GEMINI_API_KEY is not set. Check your .env file.")
    else:
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_input
            )
            st.write(response.text)

        except Exception as e:
            st.error(
                "The Gemini API is temporarily unavailable or overloaded. "
                "Please wait and try again."
            )
            st.caption(f"Technical detail: {e}")