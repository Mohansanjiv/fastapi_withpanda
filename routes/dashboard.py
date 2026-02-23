from fastapi import APIRouter
from services.sales_service import get_dashboard_metrics

router = APIRouter()

@router.get("/dashboard")
def dashboard():
    return get_dashboard_metrics()