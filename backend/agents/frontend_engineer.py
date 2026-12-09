from services.gemini_service import GeminiService


class FrontendEngineerAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_frontend_design(
        self,
        project_details
    ):

        prompt = f"""
        You are a Senior Frontend Engineer.

        Generate:

        1. Frontend Folder Structure

        2. Pages Required

        3. Reusable Components

        4. Routing Structure

        5. State Management Approach

        6. Dashboard Design

        7. Responsive Design Strategy

        8. Frontend Deployment Strategy

        Project Details:

        {project_details}

        Return professional frontend documentation.
        """

        return self.gemini.generate(prompt)