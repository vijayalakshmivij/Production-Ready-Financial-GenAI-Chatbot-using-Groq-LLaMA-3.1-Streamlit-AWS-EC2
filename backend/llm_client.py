

import os
import logging
from dotenv import load_dotenv
from groq import Groq

load_dotenv()


class LLMClient:
    """
    Handles all LLM API interactions (Groq - LLaMA 3.1).
    Keeps API logic fully separated from UI.
    """

    def __init__(self, model_name=None):
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            raise ValueError("GROQ_API_KEY not found in environment variables")

        # Model can be configured via .env
        self.model_name = model_name or os.getenv(
            "GROQ_MODEL", "llama-3.1-8b-instant"
        )

        self.client = Groq(api_key=api_key)

        logging.info(f"LLMClient initialized with model: {self.model_name}")

    def generate_response(self, prompt):
        try:
            logging.info("===== NEW API CALL =====")
            logging.info(f"Model: {self.model_name}")
            logging.info(f"Prompt Length: {len(prompt)} characters")

            chat_completion = self.client.chat.completions.create(
            messages=[
                {"role": "user", "content": prompt}
            ],
            model=self.model_name,
            temperature=0.7,
            max_tokens=800,
            )

            response = chat_completion.choices[0].message.content

            logging.info("Response received successfully.")
            return response

        except Exception as e:
            logging.error(f"Groq API Error: {str(e)}", exc_info=True)
            return "⚠️ Sorry, something went wrong while generating the response."