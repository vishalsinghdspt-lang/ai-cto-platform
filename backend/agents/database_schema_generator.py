from services.gemini_service import GeminiService


class DatabaseSchemaGenerator:

    def __init__(self):

        self.ai = GeminiService()

    def generate_schema(
        self,
        project_details
    ):

        prompt = f"""
        Generate an SQL schema.

        Include:

        1. CREATE TABLE statements

        2. Primary Keys

        3. Foreign Keys

        4. Indexes

        Project:

        {project_details}

        Return SQL only.
        """

        return self.ai.generate(
            prompt
        )