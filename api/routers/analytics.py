import json
import redis
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from typing import List
from api.database import get_db_session
from api.models import StoreMetricModel
from api.schemas import MetricsSummaryFrame, RealtimeHeatmapResponse

router = APIRouter(prefix="/api/v1/analytics", tags=["analytics"])
cache = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379, db=0)

@router.get("/occupancy", response_model=List[MetricsSummaryFrame])
def fetch_occupancy(db: Session = Depends(get_db_session)):
    return db.query(StoreMetricModel).order_by(StoreMetricModel.timestamp.desc()).limit(100).all()

@router.get("/spatial-heatmap/{camera_id}", response_model=RealtimeHeatmapResponse)
def get_spatial_heatmap(camera_id: str, db: Session = Depends(get_db_session)):
    # Aggregation path parsing frame coordinate footprints inside window limits
    records = db.query(StoreMetricModel).filter(StoreMetricModel.camera_id == camera_id).order_by(StoreMetricModel.timestamp.desc()).limit(50).all()
    coords = []
    
    for record in records:
        payload = record.raw_payload
        for entity in payload.get("tracked_entities", []):
            box = entity.get("box", [])
            if len(box) == 4:
                center_x = (box[0] + box[2]) // 2
                center_y = (box[1] + box[3]) // 2
                coords.append({"x": center_x, "y": center_y})
                
    return {"camera_id": camera_id, "coordinates": coords}