# app/routers/board.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/board",
    tags=["board"],
)

@router.get("")
def board_check():
    return {"status": "board_ok"}
