
import streamlit as st

def initialize_memory():
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

def add_to_memory(user, bot):
    st.session_state.chat_history.append({
        "user": user,
        "bot": bot
    })

    # Limit memory size (token optimization)
    if len(st.session_state.chat_history) > 7:
        st.session_state.chat_history.pop(0)