from fastapi import APIRouter
from app.models.scan_request import ScanRequest
from app.services import network_service, web_service

router = APIRouter()

@router.post("/scan")
def scan_target(request: ScanRequest):
    result = {
        "network": network_service.scan(request.target),
        "web": web_service.scan(request.target),
    }
    return result