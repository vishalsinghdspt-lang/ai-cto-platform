import json

from services.gemini_service import GeminiService


class ProductManagerAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def analyze_project(
        self,
        project_idea
    ):

        prompt = f"""
        Return ONLY valid JSON.

        Project Idea:
        {project_idea}

        Format:

        {{
            "project_name": "",
            "overview": "",
            "modules": [],
            "functional_requirements": [],
            "non_functional_requirements": [],
            "user_stories": []
        }}

        Rules:

        1. Return ONLY JSON
        2. No markdown
        3. No explanations
        4. Fill all fields

        Generate professional enterprise level output.
        """

        response = self.gemini.generate(
            prompt
        )

        try:
            return json.loads(
                response
            )

        except Exception:

            return {
                "raw_response": response
            }