import streamlit as st
from bot import get_bot_response #hehe basically importing chatbot logic

# Set page title
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

st.title("🤖 AI Chatbot")
st.write("Type a message and hit 'Send'. The bot remembers the conversation!")

# Initialize conversation history
if "history" not in st.session_state:
    st.session_state.history = []

# User input
user_input = st.text_input("You:")

if st.button("Send"):
    if user_input:
        bot_reply, st.session_state.history = get_bot_response(
            user_input, st.session_state.history
        )

        st.markdown("---")
        for msg in st.session_state.history:
            role = msg["role"]
            content = msg["content"]
            if role == "user":
                st.markdown(f"**You:** {content}")
            else:
                st.markdown(f"**Bot:** {content}")
