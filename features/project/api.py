from fastapi import APIRouter

from .create_project.endpoint import router as create_project_router

router = APIRouter(prefix="/project", tags=["project"])

router.include_router(create_project_router)
