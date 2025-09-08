import streamlit as st
from model_client import get_response
from classifier import classify_message
from logger import log_message

st.title("🧠 TherapyBuddy")
st.write("A simple AI chatbot for emotional support. (Demo project)")

if "chat" not in st.session_state:
    st.session_state.chat = []

user_input = st.text_input("You:", "")

if st.button("Send") and user_input.strip():
    # Classify mood
    sentiment = classify_message(user_input)
    # Generate bot response
    response = get_response(user_input)
    # Log message
    log_message(user_input, response, sentiment)

    st.session_state.chat.append(("You", user_input))
    st.session_state.chat.append(("TherapyBuddy", response))

# Display chat
for role, msg in st.session_state.chat:
    st.write(f"**{role}:** {msg}")
