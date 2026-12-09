from fastapi import APIRouter
from pydantic import BaseModel

from services.ai_service import AIService

router = APIRouter()

service = AIService()


class ProjectRequest(BaseModel):
    idea: str


@router.post("/project/analyze")
def analyze_project(
    request: ProjectRequest
):

    return service.generate_project_analysis(
        request.idea
    )