from google import genai
from config.settings import settings

client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)

response = client.models.generate_content(
    model=settings.GEMINI_MODEL,
    contents=["What is 2+2?"]
)

print(response.text)