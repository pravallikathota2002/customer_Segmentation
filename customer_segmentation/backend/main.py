from fastapi import FastAPI
from app.router import router

app = FastAPI(title="Customer Segmentation API")
app.include_router(router)