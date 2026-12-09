import os


class ProjectScaffolder:

    @staticmethod
    def create_structure(
        base_path
    ):

        folders = [

            "backend",

            "backend/routes",

            "backend/models",

            "backend/services",

            "frontend",

            "frontend/components",

            "frontend/pages",

            "database",

            "docs"
        ]

        for folder in folders:

            os.makedirs(
                f"{base_path}/{folder}",
                exist_ok=True
            )