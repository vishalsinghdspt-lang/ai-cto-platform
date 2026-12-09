from services.gemini_service import GeminiService


class UIUXDesignerAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_uiux(
        self,
        project_details
    ):

        prompt = f"""
        You are a Senior UI/UX Designer.

        Project:

        {project_details}

        Generate:

        1. Pages

        2. Navigation

        3. Dashboard Structure

        4. Components

        5. Design System

        6. User Journey

        Return detailed UI/UX documentation.
        """

        return self.gemini.generate(
            prompt
        )