from fastapi import APIRouter

router = APIRouter(tags=["summary"])


@router.get("/summary")
async def get_summary():
    # Phase 3에서 구현
    return {"total_amount": 0, "this_month_amount": 0, "category_summary": []}
