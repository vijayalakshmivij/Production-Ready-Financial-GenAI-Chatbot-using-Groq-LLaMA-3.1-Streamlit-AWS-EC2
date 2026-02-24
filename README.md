
# 💰 AI Financial Advisor Chatbot

A production-ready domain-specific AI chatbot built using Streamlit and Groq (LLaMA 3.1).  
This chatbot provides structured educational financial guidance with multi-turn memory support.

---

## 🚀 Features

- 🔹 LLM Integration using Groq (LLaMA 3.1)
- 🔹 Advanced Prompt Engineering
- 🔹 Multi-Turn Conversation Memory
- 🔹 Modular Backend Architecture
- 🔹 Logging and Error Handling
- 🔹 Token Usage Optimization
- 🔹 Environment-based Configuration
- 🔹 Streamlit Chat UI
- 🔹 AWS EC2 Deployable

---

## 🏗️ System Architecture
User
→ Streamlit UI (app.py)
→ Prompt Manager
→ LLM Client (Groq API)
→ Response Processing
→ Memory Manager
→ UI Rendering

📂 Project Structure
financial_advisor_chatbot/
│
├── app.py # Streamlit UI
├── config.py # Configuration settings
├── requirements.txt
├── README.md
├── .env # Environment variables (not pushed)
│
├── backend/
│ ├── llm_client.py # Groq API integration
│ ├── prompt_manager.py # Advanced prompt engineering
│ ├── memory_manager.py # Session memory management
│
├── logs/ # Application logs


---

## ⚙️ Tech Stack

- Python
- Streamlit
- Groq API (LLaMA 3.1)
- dotenv
- AWS EC2 (Deployment)

---

## 🔐 Environment Variables

Create a `.env` file:
GROQ_API_KEY=your_api_key_here
GROQ_MODEL=llama-3.1-8b-instant

---

## ▶️ Local Setup

1. Clone the repository
2. Install dependencies
pip install -r requirements.txt
3. Run the application
streamlit run app.py


---

## ☁️ AWS EC2 Deployment Steps

1. Launch Ubuntu EC2 instance
2. Open Port 8501 in Security Group
3. Install Python & dependencies
4. Upload project
5. Set environment variables
6. Run:
streamlit run app.py --server.port 8501 --server.address 0.0.0.0
Access via:http://EC2_PUBLIC_IP:8501

---

## 📌 Key Design Principles

- Clean architecture
- Separation of concerns
- Configuration-driven design
- Secure API key management
- Structured prompt engineering
- Production-level logging

---

## ⚠️ Disclaimer

This chatbot provides educational financial guidance only.  
It does not provide professional investment advice.

---

## 👩‍💻 Author

Vijayalakshmi Vijii