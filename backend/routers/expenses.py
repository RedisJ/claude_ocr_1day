from fastapi import APIRouter

router = APIRouter(tags=["expenses"])


@router.get("/expenses")
async def list_expenses():
    # Phase 3에서 구현
    return []


@router.get("/expenses/{expense_id}")
async def get_expense(expense_id: str):
    return {"message": f"Phase 3 구현 예정: {expense_id}"}


@router.put("/expenses/{expense_id}")
async def update_expense(expense_id: str):
    return {"message": f"Phase 3 구현 예정: {expense_id}"}


@router.delete("/expenses/{expense_id}")
async def delete_expense(expense_id: str):
    return {"message": f"Phase 3 구현 예정: {expense_id}"}
