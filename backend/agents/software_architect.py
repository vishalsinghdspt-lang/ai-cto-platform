from services.gemini_service import GeminiService


class SoftwareArchitectAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_architecture(
        self,
        project_requirements
    ):

        prompt = f"""
        You are a Senior Software Architect.

        Based on the following project details:

        {project_requirements}

        Generate:

        1. Architecture Pattern

        2. Recommended Frontend

        3. Recommended Backend

        4. Database

        5. Authentication

        6. Security

        7. Deployment

        8. Scalability Plan

        Return professional architecture documentation.
        """

        return self.gemini.generate(
            prompt
        )