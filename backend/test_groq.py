from services.gemini_service import GeminiService

service = GeminiService()

print(
    service.generate(
        "Say Hello"
    )
)