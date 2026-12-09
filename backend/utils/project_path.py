class ProjectPath:

    @staticmethod
    def get_path(
        project_name
    ):

        folder_name = (
            project_name
            .strip()
            .lower()
            .replace(
                " ",
                "-"
            )
        )

        return (
            f"generated-projects/{folder_name}"
        )
