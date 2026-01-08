from fastapi import FastAPI
from app.routers import predictions

app = FastAPI(title="API Backend con IA Integrada")

app.include_router(predictions.router)
