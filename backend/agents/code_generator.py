from services.gemini_service import GeminiService


class CodeGeneratorAgent:

    def __init__(self):

        self.ai = GeminiService()

    def generate_backend_code(
        self,
        project_details
    ):

        prompt = f"""
Generate a FastAPI backend project.

Include:

1. Folder Structure

2. Models

3. Routers

4. Authentication

5. Database Integration

Project:

{project_details}
"""

        return self.ai.generate(
            prompt
        )

    def generate_frontend_code(
        self,
        project_details
    ):

        prompt = f"""
Generate a Next.js frontend project.

Include:

1. Folder Structure

2. Pages

3. Components

4. Tailwind Styling

5. API Integration

Project:

{project_details}
"""

        return self.ai.generate(
            prompt
        )