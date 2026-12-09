import os
import json


class FileWriter:

    @staticmethod
    def save_project_documents(
        project_name,
        brd,
        architecture,
        database,
        uiux,
        backend_design,
        frontend_design,
        blueprint_content,
        roadmap,
        cost_estimation,
        team_structure,
        api_specification,
        security_review,
        devops_strategy,
        database_schema,
        testing_strategy
    ):

        folder_name = (
            str(project_name)
            .strip()
            .replace("\n", "")
            .replace("\r", "")
            .lower()
            .replace(" ", "-")
        )

        path = (
            f"generated-projects/{folder_name}"
        )

        os.makedirs(
            path,
            exist_ok=True
        )

        with open(
            f"{path}/brd.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                json.dumps(
                    brd,
                    indent=4
                )
            )

        with open(
            f"{path}/architecture.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(architecture)

        with open(
            f"{path}/database.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(database)

        with open(
            f"{path}/uiux.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(uiux)

        with open(
            f"{path}/backend.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(backend_design)

        with open(
            f"{path}/frontend.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(frontend_design)

        with open(
            f"{path}/complete_project_blueprint.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                blueprint_content
            )  

        with open(
            f"{path}/roadmap.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                roadmap
            )

        with open(
            f"{path}/cost_estimation.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                cost_estimation
            )


        with open(
            f"{path}/team_structure.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                team_structure
            )


        with open(
            f"{path}/api_specification.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                api_specification
            )


        with open(
            f"{path}/security_review.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                security_review
            )


        with open(
            f"{path}/devops_strategy.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                devops_strategy
            )

        with open(
            f"{path}/schema.sql",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                database_schema
            )

        with open(
            f"{path}/testing_strategy.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                testing_strategy
            )
    