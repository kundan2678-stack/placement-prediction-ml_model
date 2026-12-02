from fastapi import APIRouter

router = APIRouter(prefix="/predictions", tags=["predictions"])


@router.post("")
def create_prediction_placeholder():
    raise NotImplementedError("Prediction service is implemented in Phase 3")
