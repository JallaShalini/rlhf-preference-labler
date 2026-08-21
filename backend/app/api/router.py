from fastapi import APIRouter
from app.api.routes import health, pairs, labels, analytics, export

api_router = APIRouter()

api_router.include_router(health.router, tags=["health"])
api_router.include_router(pairs.router, tags=["pairs"])
api_router.include_router(labels.router, tags=["labels"])
api_router.include_router(analytics.router, tags=["analytics"])
api_router.include_router(export.router, tags=["export"])
