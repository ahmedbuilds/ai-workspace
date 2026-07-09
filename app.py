from openai import OpenAI
from dotenv import load_dotenv
from datetime import datetime
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)


def show_menu():
    print("\nChoose a mode:")
    print("1. General Chat")
    print("2. Summarize")
    print("3. Brainstorm")
    print("4. Rewrite")
    print("5. Study Helper")
    print("6. View History")
    print("7. Exit")


def get_prompt(choice, user_input):
    if choice == "1":
        mode = "General Chat"
        prompt = f"""
You are a helpful AI assistant.

Respond clearly and helpfully to the user's request.

User request:
{user_input}
"""

    elif choice == "2":
        mode = "Summarize"
        prompt = f"""
You are an expert summarizer.

Summarize the following text clearly and concisely.
Use bullet points when helpful.

Text:
{user_input}
"""

    elif choice == "3":
        mode = "Brainstorm"
        prompt = f"""
You are a creative brainstorming assistant.

Generate practical, interesting ideas based on the user's request.
Organize the ideas clearly.

User request:
{user_input}
"""

    elif choice == "4":
        mode = "Rewrite"
        prompt = f"""
You are an expert writing assistant.

Rewrite the user's text to make it clearer, smoother, and more polished.
Keep the original meaning.

Text:
{user_input}
"""

    elif choice == "5":
        mode = "Study Helper"
        prompt = f"""
You are a helpful study coach.

Help the user understand, study, or practice the topic they give you.
Explain clearly like you're helping a high school student.

User request:
{user_input}
"""

    else:
        return None, None

    return mode, prompt


def save_history(mode, user_input, ai_response):
    with open("history.txt", "a", encoding="utf-8") as file:
        file.write("\n" + "=" * 50 + "\n")
        file.write(f"Time: {datetime.now()}\n")
        file.write(f"Mode: {mode}\n\n")
        file.write(f"User Input:\n{user_input}\n\n")
        file.write(f"AI Response:\n{ai_response}\n")

def view_history():
    try:
        with open("history.txt", "r", encoding="utf-8") as file:
            history = file.read()

            if history.strip() == "":
                print("\nNo history yet.")
            else:
                print("\n--- HISTORY ---")
                print(history)

    except FileNotFoundError:
        print("\nNo history file found yet. Use an AI tool first.")


print("AI Workspace starting...")

while True:
    show_menu()

    choice = input("\nEnter a number from 1-7: ")

    if choice == "6":
      view_history()
      continue

    if choice == "7":
        print("\nExiting AI Workspace. See you next time.")
        break

    user_input = input("\nEnter your request: ")

    mode, prompt = get_prompt(choice, user_input)

    if prompt is None:
        print("Invalid choice. Please choose a number from 1-5.")
        continue

    print(f"\nMode selected: {mode}")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    ai_response = response.output_text

    print("\n--- AI RESPONSE ---\n")
    print(ai_response)

    save_history(mode, user_input, ai_response)

    again = input("\nDo another task? (y/n): ")

    if again.lower() != "y":
        print("\nExiting AI Workspace. See you next time.")
        break