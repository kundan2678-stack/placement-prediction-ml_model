from fastapi import APIRouter

router = APIRouter(prefix="/students", tags=["students"])


@router.get("/health")
def student_health():
    return {"status": "ready"}
