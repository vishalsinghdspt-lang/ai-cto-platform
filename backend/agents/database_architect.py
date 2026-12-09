from services.gemini_service import GeminiService


class DatabaseArchitectAgent:

    def __init__(self):
        self.gemini = GeminiService()

    def generate_database_design(
        self,
        project_info
    ):

        prompt = f"""
        You are a Senior Database Architect.

        Based on the following project information:

        {project_info}

        Generate:

        1. Database Type

        2. Tables

        3. Relationships

        4. Primary Keys

        5. Foreign Keys

        6. Indexing Strategy

        7. Scaling Strategy

        Return professional database documentation.
        """

        return self.gemini.generate(prompt)