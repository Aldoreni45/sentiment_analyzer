import os
import json
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# -------- Load ENV --------
load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")

client = Groq(api_key=GROQ_API_KEY)


# -------- Groq Sentiment Function (JSON enforced) --------
def get_sentiment_groq(text: str) -> str:
    prompt = f"""
You are a sentiment analysis API.

Return ONLY valid JSON in this exact format:
{{
  "sentiment": "Positive | Neutral | Negative",
  "confidence": number_between_0_and_100
}}

Analyze this text:
\"\"\"{text}\"\"\"
"""

    response = client.chat.completions.create(
    model="llama-3.1-8b-instant",
    messages=[
        {"role": "user", "content": prompt}
    ],
    temperature=0
)



    raw = response.choices[0].message.content.strip()

    # Extract JSON safely
    try:
        data = json.loads(raw)
    except Exception:
        start = raw.find("{")
        end = raw.rfind("}") + 1
        data = json.loads(raw[start:end])

    sentiment = data["sentiment"]
    confidence = data["confidence"]

    return f"Sentiment: {sentiment}\nConfidence: {confidence}"


# -------- Main Sentiment Wrapper --------
def get_sentiment(text: str) -> str:
    return get_sentiment_groq(text)


# -------- Streamlit Chat UI --------
def run_streamlit():
    st.set_page_config(page_title="Sentiment Analysis Chatbot", page_icon="💬")

    st.title("💬 Sentiment Analysis Chatbot")
    st.success("⚡ Powered by Groq + LLaMA3")

    if "chat" not in st.session_state:
        st.session_state.chat = []

    user_input = st.chat_input("Type a message...")

    if user_input:
        with st.spinner("Analyzing sentiment..."):
            result = get_sentiment(user_input)

        st.session_state.chat.append(("user", user_input))
        st.session_state.chat.append(("assistant", result))

    # Display chat
    for role, msg in st.session_state.chat:
        with st.chat_message(role):
            st.markdown(msg)


# -------- Main Entry --------
if __name__ == "__main__":
    run_streamlit()
