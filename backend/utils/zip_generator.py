import os
import zipfile


class ZipGenerator:

    @staticmethod
    def create_zip(
        project_name
    ):

        folder_name = (
            str(project_name)
            .strip()
            .replace("\n", "")
            .replace("\r", "")
            .lower()
            .replace(" ", "-")
        )
        folder_path = (
            f"generated-projects/{folder_name}"
        )

        zip_path = (
            f"{folder_path}.zip"
        )

        with zipfile.ZipFile(
            zip_path,
            "w",
            zipfile.ZIP_DEFLATED
        ) as zipf:

            for root, dirs, files in os.walk(
                folder_path
            ):

                for file in files:

                    file_path = os.path.join(
                        root,
                        file
                    )

                    zipf.write(
                        file_path,
                        os.path.relpath(
                            file_path,
                            folder_path
                        )
                    )

        return zip_path