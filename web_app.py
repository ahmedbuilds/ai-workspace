from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import streamlit as st
import os
import json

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
    new_entry = {
        "time": str(datetime.now()),
        "mode": mode,
        "user_input": user_input,
        "ai_response": ai_response
    }

    try:
        with open("history.json", "r", encoding="utf-8") as file:
            history = json.load(file)
    except FileNotFoundError:
        history = []

    history.append(new_entry)

    with open("history.json", "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

def load_history():
    try:
        with open("history.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def clear_history():
    with open("history.json", "w", encoding="utf-8") as file:
        json.dump([], file, indent=4)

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
    st.title("History Dashboard")

    history = load_history()

    if st.button("Clear History"):
        clear_history()
        st.success("History cleared.")
        st.rerun()

    if len(history) == 0:
        st.info("No history yet. Use an AI tool first.")
    else:
        st.metric("Total Saved Tasks", len(history))

        modes = sorted(set(entry["mode"] for entry in history))

        selected_mode = st.selectbox(
            "Filter by mode:",
            ["All"] + modes
        )

        if selected_mode == "All":
            filtered_history = history
        else:
            filtered_history = [
                entry for entry in history if entry["mode"] == selected_mode
            ]

        st.write(f"Showing {len(filtered_history)} saved entries.")

        for entry in reversed(filtered_history):
            with st.expander(f"{entry['mode']} - {entry['time']}"):
                st.subheader("User Input")
                st.write(entry["user_input"])

                st.subheader("AI Response")
                st.write(entry["ai_response"])