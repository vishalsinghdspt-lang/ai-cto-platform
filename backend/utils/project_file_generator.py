import os


class ProjectFileGenerator:

    @staticmethod
    def create_backend_files(
        path
    ):

        files = {

            "backend/app.py":
"""
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def health():

    return {
        "status": "ok"
    }
""",

            "backend/routes.py":
"""
from fastapi import APIRouter

router = APIRouter()
""",

            "backend/models.py":
"""
# Database models
"""
        }

        for file_path, content in files.items():

            full_path = (
                f"{path}/{file_path}"
            )

            with open(
                full_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    content
                )

    @staticmethod
    def create_frontend_files(
        path
    ):

        files = {

            "frontend/page.tsx":
"""
export default function Home() {

  return (
    <div>
      Generated Project
    </div>
  );
}
"""
        }

        for file_path, content in files.items():

            full_path = (
                f"{path}/{file_path}"
            )

            with open(
                full_path,
                "w",
                encoding="utf-8"
            ) as file:

                file.write(
                    content
                )