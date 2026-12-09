class CodeWriter:

    @staticmethod
    def save_code(
        path,
        backend_code,
        frontend_code
    ):

        with open(
            f"{path}/backend_code.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                backend_code
            )

        with open(
            f"{path}/frontend_code.md",
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                frontend_code
            )