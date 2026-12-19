
from fastapi import APIRouter

from app.services.network_service import scan_wifi_interface

router = APIRouter(
    prefix="/network",
    tags=["Network Discovery"],
)


@router.get("/interfaces")
def get_wifi_interfaces():
    return {
        "success": True,
        "data": scan_wifi_interface(),
    }
