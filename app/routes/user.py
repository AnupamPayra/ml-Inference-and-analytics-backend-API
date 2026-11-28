from fastapi import APIRouter, Depends
from fastapi.responses import JSONResponse
from sqlmodel import Session
from app.database.database import get_session
from app.models.models import PredictionLogValidation, PredictionLogResponse
from app.models.scheema import ModelRun, PredictionLog
from exception import ModelNotFound

route = APIRouter(prefix="/user", tags=["User management"])


@route.post("/prediction/{model_id}", response_model=PredictionLogResponse, status_code=201)
def make_prediction(
    model_id: int,
    data: PredictionLogValidation,
    session: Session = Depends(get_session)
    ):

    model_data = session.get(ModelRun, model_id)
    if not model_data:
        raise ModelNotFound(model_id)
    
    final_data = PredictionLog(**data.model_dump())
    final_data.model_id = model_id
    final_data.predicted_output = "200000"
    session.add(final_data)
    session.commit()
    session.refresh(final_data)
    return final_data

