from fastapi import FastAPI

from features.project.api import router as project_router

app = FastAPI()

app.include_router(project_router)

@app.get("/")
async def root():
    return {"message": "Hello World"}

if __name__ == "__main__":
    ...
