import os
import importlib


def _load_env():
    try:
        dotenv = importlib.import_module("dotenv")
        dotenv.load_dotenv()
    except (ImportError, AttributeError):
        # Allow the application to run even if python-dotenv is not installed.
        for env_path in (os.path.join(os.getcwd(), ".env"), os.path.join(os.path.dirname(__file__), ".env")):
            if os.path.isfile(env_path):
                with open(env_path, encoding="utf-8") as env_file:
                    for line in env_file:
                        line = line.strip()
                        if not line or line.startswith("#") or "=" not in line:
                            continue
                        key, value = line.split("=", 1)
                        os.environ.setdefault(key.strip(), value.strip().strip("\"'"))
                break


_load_env()

class Settings:

    PROJECT_NAME = "AI CTO Platform"

    OPENAI_API_KEY = os.getenv(
        "OPENAI_API_KEY"
    )

    GEMINI_API_KEY = os.getenv(
        "GEMINI_API_KEY"
    )

    GEMINI_MODEL = os.getenv(
        "GEMINI_MODEL"
    )

    OPENROUTER_API_KEY = os.getenv(
        "OPENROUTER_API_KEY"
    )

    GROQ_API_KEY = os.getenv(
        "GROQ_API_KEY"
    )
        

settings = Settings()