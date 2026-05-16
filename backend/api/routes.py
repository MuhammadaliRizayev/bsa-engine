from fastapi import APIRouter
from backend.services.bsa import calculate_bsa

router = APIRouter()

@router.post("/bsa")
async def bsa(data: dict):

    height = float(data["height"])
    weight = float(data["weight"])

    result = calculate_bsa(height, weight)

    return {
        "success": True,
        "bsa": result
    }