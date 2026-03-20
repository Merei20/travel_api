from fastapi import FastAPI
from app.api.agency_api import router as agency_router

app = FastAPI(title="Travel Agency API")

app.include_router(agency_router)


@app.get("/")
def root():
    return {"message": "Travel Agency API is running"}