from fastapi import APIRouter

router = APIRouter(tags=["upload"])


@router.post("/upload")
async def upload_receipt():
    # Phase 2에서 구현
    return {"message": "Upload endpoint - Phase 2 구현 예정"}
