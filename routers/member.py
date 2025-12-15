# app/routers/member.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/member",
    tags=["member"],
)

@router.get("")
def member_check():
    return {"status": "member_ok"}
