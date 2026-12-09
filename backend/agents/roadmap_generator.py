from services.gemini_service import GeminiService


class RoadmapGeneratorAgent:

    def __init__(self):

        self.ai = GeminiService()

    def generate_roadmap(
        self,
        project_details
    ):

        prompt = f"""
        You are a CTO.

        Create a realistic software
        development roadmap.

        Include:

        1. Requirement Gathering

        2. Architecture Design

        3. Database Design

        4. Backend Development

        5. Frontend Development

        6. Testing

        7. Deployment

        8. Maintenance

        Project:

        {project_details}

        Format the roadmap
        phase by phase.
        """

        return self.ai.generate(
            prompt
        )