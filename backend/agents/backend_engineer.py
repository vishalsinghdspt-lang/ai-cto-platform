from services.gemini_service import GeminiService


class BackendEngineerAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_backend_design(
        self,
        project_details
    ):

        prompt = f"""
        Generate:

        1. Backend Folder Structure

        2. Main API Endpoints

        3. Authentication Strategy

        Project:

        {project_details}
        """

        return self.gemini.generate(prompt)