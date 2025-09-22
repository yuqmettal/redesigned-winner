from http.client import HTTPException

from fastapi import APIRouter, Depends

from core.db import get_db
from features.project.create_project.handler import CreateProjectHandler
from features.project.create_project.schema import CreateProjectResponse, CreateProjectPayload

router = APIRouter()


@router.post("/", response_model=CreateProjectResponse)
async def create_project(project_data: CreateProjectPayload, db_connection=Depends(get_db)) -> CreateProjectResponse:
    try:
        handler = CreateProjectHandler(db_connection)
        project = await handler.handle(project_data)
        return project
    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

    ...

