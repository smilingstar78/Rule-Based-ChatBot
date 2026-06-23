import streamlit as st
from datetime import datetime
from random import choice

# ---------------------------
# Page Config
# ---------------------------
st.set_page_config(
    page_title="Rule-Based Chatbot",
    page_icon=" ",
    layout="centered"
)

# ---------------------------
# Bot Logic
# ---------------------------
def get_response(user):

    user = user.lower().strip()

    greeting_responses = [
        "Hello!",
        "Hi there!",
        "Hey! How can I help you today?",
        "Nice to see you!",
        "Greetings, human!",
        "Welcome back!"
    ]

    thanks_responses = [
        "You're welcome!",
        "Happy to help!",
        "Anytime!",
        "Glad I could help."
    ]

    goodbye_responses = [
        "Goodbye!",
        "See you later!",
        "Take care!",
        "Have a great day!"
    ]

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs! 😂",
        "Why do Python programmers wear glasses? Because they can't C. 😎",
        "Why was the computer cold? It left its Windows open! 🤣"
    ]

    # Greetings
    if any(word in user for word in [
        "hello", "hi", "hey", "hola",
        "good morning", "good afternoon",
        "good evening", "yo", "wassup"
    ]):
        return choice(greeting_responses)

    elif "how are you" in user:
        return "I'm doing great! Thanks for asking. 😄"

    elif "your name" in user or "who are you" in user:
        return "I am a Rule-Based Chatbot built with Python and Streamlit."

    elif "time" in user:
        return datetime.now().strftime("Current Time: %I:%M %p")

    elif "date" in user:
        return datetime.now().strftime("Today's Date: %d-%m-%Y")

    elif any(word in user for word in [
        "thanks",
        "thank you",
        "thx"
    ]):
        return choice(thanks_responses)

    elif "favorite color" in user:
        return "My favorite color is blue. 🔵"

    elif "joke" in user:
        return choice(jokes)

    elif any(word in user for word in [
        "bye",
        "goodbye",
        "see you"
    ]):
        return choice(goodbye_responses)

    elif "weather" in user:
        return "Sorry, I cannot check live weather."

    elif "python" in user:
        return "Python is an amazing programming language! 🐍"

    elif "ai" in user:
        return "AI enables machines to learn and solve problems intelligently. 🤖"

    elif "motivate me" in user:
        return "Success comes from consistency, not perfection. Keep going!"

    elif "help" in user:
        return """
I can answer:

• Greetings
• Date
• Time
• Jokes
• AI Questions
• Python Questions
• Motivation
• Favorite Color
• Basic Conversation
"""

    else:
        return "Sorry, I don't understand that. 😅"


# ---------------------------
# UI
# ---------------------------

st.title("Rule-Based Chatbot")

st.markdown(
    """
    Ask me something!

    Examples:
    - Hello
    - What is your name?
    - Tell me a joke
    - What time is it?
    - Motivate me
    """
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:

    # User message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Bot response
    response = get_response(user_input)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    with st.chat_message("assistant"):
        st.markdown(response)