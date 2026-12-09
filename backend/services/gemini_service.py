from groq import Groq

from config.settings import settings


class GeminiService:

    def __init__(self):
        self.client = Groq(
            api_key=settings.GROQ_API_KEY
        )

    def generate(self, prompt):

        try:

            response = self.client.chat.completions.create(
                model="openai/gpt-oss-20b",
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.7,
            )

            return (
                response
                .choices[0]
                .message
                .content
            )

        except Exception as e:

            return f"Groq Error: {str(e)}"