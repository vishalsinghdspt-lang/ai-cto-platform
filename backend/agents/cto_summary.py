import json

from services.gemini_service import GeminiService


class CTOSummaryAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_summary(
        self,
        project_idea: str
    ):

        prompt = f"""
Return ONLY valid JSON.

Analyze this software project:

{project_idea}

Format:

{{
  "complexity":"",
  "timeline":"",
  "team_size":"",
  "estimated_cost":"",
  "risk_level":"",
  "recommended_stack":[]
}}

Do not add any markdown.
"""

        response = self.gemini.generate(
            prompt
        )

        try:
            return json.loads(response)

        except Exception:
            return {
                "complexity": "Unknown",
                "timeline": "Unknown",
                "team_size": "Unknown",
                "estimated_cost": "Unknown",
                "risk_level": "Unknown",
                "recommended_stack": []
            }