from fastapi import APIRouter

from .health import router as health_router
from .register import router as register_router
from .authenticate import router as authenticate_router

router = APIRouter()

router.include_router(health_router)

router.include_router(register_router)

router.include_router(authenticate_router)