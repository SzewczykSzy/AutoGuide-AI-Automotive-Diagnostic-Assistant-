from fastapi import APIRouter, Depends, HTTPException

from app.models.schemas import DiagnosticRequest, DiagnosticResponse
from app.services.diagnostic_service import AutoGuideService
from app.services.llm_client import LocalLLMClient
from app.core.config import settings


router = APIRouter(prefix="/v1", tags=["Diagnosis"])


def get_diagnostic_service() -> AutoGuideService:
    llm_client = LocalLLMClient(base_url=settings.MODEL_ENDPOINT)
    return AutoGuideService(llm_client)

@router.post("/diagnose", response_model=DiagnosticResponse)
async def diagnose_vehicle(
    request: DiagnosticRequest,
    service: AutoGuideService = Depends(get_diagnostic_service)
):
    try:
        return await service.diagnose_full(request)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))