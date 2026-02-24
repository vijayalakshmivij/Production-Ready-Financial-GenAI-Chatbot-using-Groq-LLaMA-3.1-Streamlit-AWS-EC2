
#def build_prompt(user_input, chat_history):

  #  system_prompt = """
#You are a certified financial education assistant.

#Rules:
# Provide structured financial guidance.

   # 1. Explanation
   # 2. Practical Steps
    #3. Risk Level (Low/Medium/High)
    #4. Disclaimer

#Tone: Professional and clear.
#"""

   # context = ""
   # for chat in chat_history[-5:]:
     #   context += f"User: {chat['user']}\nAssistant: {chat['bot']}\n"

    #final_prompt = f"""
#{system_prompt}

#Conversation History:
#{context}

#User Question:
#{user_input}
#Provide structured financial advice.
#"""
#return final_prompt

def build_prompt(user_input, chat_history):
    """
    Builds a structured financial advisory prompt
    including conversation memory and domain constraints.
    """

    # Limit memory to last 5 conversations (token optimization)
    chat_history = chat_history[-5:]

    # Structured System Prompt
    system_prompt = """
You are a professional AI Financial Advisor.

Guidelines:
1. Provide educational financial guidance only.
2. Do not give guaranteed returns or illegal advice.
3. Always mention risk considerations.
4. Encourage diversification and long-term thinking.
5. Keep explanations beginner-friendly.
6. Structure responses clearly.
"""

    # Build conversation history
    conversation_context = ""
    for chat in chat_history:
        conversation_context += f"User: {chat['user']}\n"
        conversation_context += f"Assistant: {chat['bot']}\n"

    # Final structured prompt
    final_prompt = f"""
{system_prompt}

Previous Conversation:
{conversation_context}

Current Question:
{user_input}

Respond in this structured format:

1. Overview
2. Suggested Strategy
3. Risk Considerations
4. Practical Next Steps
"""

    return final_prompt