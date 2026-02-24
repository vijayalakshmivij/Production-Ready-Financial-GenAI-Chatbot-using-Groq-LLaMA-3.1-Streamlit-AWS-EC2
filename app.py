
import streamlit as st
import logging

from backend.llm_client import LLMClient
from backend.prompt_manager import build_prompt
from backend.memory_manager import initialize_memory, add_to_memory

# ------------------ Logging Setup ------------------ #
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
LOG_DIR = os.path.join(BASE_DIR, "logs")

# Create logs directory if not exists
os.makedirs(LOG_DIR, exist_ok=True)

LOG_FILE = os.path.join(LOG_DIR, "app.log")

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ------------------ Page Config ------------------ #
st.set_page_config(
    page_title="AI Financial Advisor",
    page_icon="💰",
    layout="wide"
)

st.title("💰 AI Financial Advisor Chatbot")
st.markdown("⚠️ *This chatbot provides educational financial guidance only. Not professional investment advice.*")

# ------------------ Initialize Memory ------------------ #
initialize_memory()

# ------------------ Initialize LLm Client ------------------ #
client = LLMClient()

# ------------------ Chat Input ------------------ #
user_input = st.chat_input("Ask your financial question...")

if user_input:
    logging.info(f"User Question: {user_input}")

    with st.spinner("Analyzing your financial query..."):
        prompt = build_prompt(user_input, st.session_state.chat_history)

        response = client.generate_response(prompt)

        logging.info(f"Bot Response: {response}")

        add_to_memory(user_input, response)

# ------------------ Display Chat History ------------------ #
for chat in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(chat["user"])

    with st.chat_message("assistant"):
        st.write(chat["bot"])