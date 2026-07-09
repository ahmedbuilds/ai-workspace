from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import streamlit as st
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def get_prompt(mode, user_input):
    if mode == "General Chat":
        return f"""
You are a helpful AI assistant.

Respond clearly and helpfully to the user's request.

User request:
{user_input}
"""

    elif mode == "Summarize":
        return f"""
You are an expert summarizer.

Summarize the following text clearly and concisely.
Use bullet points when helpful.

Text:
{user_input}
"""

    elif mode == "Brainstorm":
        return f"""
You are a creative brainstorming assistant.

Generate practical, interesting ideas based on the user's request.
Organize the ideas clearly.

User request:
{user_input}
"""

    elif mode == "Rewrite":
        return f"""
You are an expert writing assistant.

Rewrite the user's text to make it clearer, smoother, and more polished.
Keep the original meaning.

Text:
{user_input}
"""

    elif mode == "Study Helper":
        return f"""
You are a helpful study coach.

Help the user understand, study, or practice the topic they give you.
Explain clearly like you're helping a high school student.

User request:
{user_input}
"""


def save_history(mode, user_input, ai_response):
    with open("history.txt", "a", encoding="utf-8") as file:
        file.write("\n" + "=" * 50 + "\n")
        file.write(f"Time: {datetime.now()}\n")
        file.write(f"Mode: {mode}\n\n")
        file.write(f"User Input:\n{user_input}\n\n")
        file.write(f"AI Response:\n{ai_response}\n")

def load_history():
    try:
        with open("history.txt", "r", encoding="utf-8") as file:
            return file.read()
    except FileNotFoundError:
        return ""

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to:",
    ["AI Tools", "History"]
)

if page == "AI Tools":
    st.title("AI Workspace")
    st.write("Choose a tool, enter your request, and get an AI-powered response.")

mode = st.selectbox(
    "Choose a mode:",
    ["General Chat", "Summarize", "Brainstorm", "Rewrite", "Study Helper"]
)

user_input = st.text_area("Enter your request:")

if st.button("Run AI Tool"):
    if user_input.strip() == "":
        st.warning("Please enter a request first.")
    else:
        prompt = get_prompt(mode, user_input)

        with st.spinner("Thinking..."):
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=prompt
            )

        ai_response = response.output_text

        st.subheader("AI Response")
        st.write(ai_response)

        save_history(mode, user_input, ai_response)

        st.success("Saved to history.")

elif page == "History":
    st.title("History")

    history = load_history()

    if history.strip() == "":
        st.info("No history yet. Use an AI tool first.")
    else:
        st.text_area("Saved History", history, height=500)