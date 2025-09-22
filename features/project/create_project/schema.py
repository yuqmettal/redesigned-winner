from pydantic import BaseModel


class CreateProjectResponse(BaseModel):
    id: int
    name: str
    description: str


class CreateProjectPayload(BaseModel):
    name: str
    description: str
