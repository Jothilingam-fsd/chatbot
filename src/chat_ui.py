import streamlit as st
from .api_client import ask_flowise

def render_chat_ui():
    st.title("Chatbot UI")

    # Load CSS
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

    # Chat History
    if "messages" not in st.session_state:
        st.session_state.messages = []

    user_input = st.text_input("Ask something:")

    if st.button("Send") and user_input.strip():
        st.session_state.messages.append(("You", user_input))

        reply = ask_flowise(user_input)
        st.session_state.messages.append(("AI", reply))

    # Display chat
    for sender, msg in st.session_state.messages:
        if sender == "You":
            st.markdown(f"<div class='user-msg'>{msg}</div>", unsafe_allow_html=True)
        else:
            st.markdown(f"<div class='bot-msg'>{msg}</div>", unsafe_allow_html=True)
