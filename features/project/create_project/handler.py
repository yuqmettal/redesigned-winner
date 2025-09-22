from databases import Database

from features.project.create_project.schema import CreateProjectPayload, CreateProjectResponse


class CreateProjectHandler:
    def __init__(self, db: Database):
        self.db = db

    async def handle(self, project_data: CreateProjectPayload) -> CreateProjectResponse:

        ...
