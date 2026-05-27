import os

from groq import Groq

from dotenv import load_dotenv

load_dotenv()


class GroqLLM:

    def __init__(self):

        self.client = Groq(
            api_key=os.getenv(
                "GROQ_API_KEY"
            )
        )

        self.model = (
            "llama-3.3-70b-versatile"
        )

    def generate_response(
        self,
        prompt
    ):

        completion = (
            self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.1,
                max_tokens=1024
            )
        )

        return (
            completion
            .choices[0]
            .message
            .content
        )