from pydantic import BaseModel
from datetime import datetime
from typing import Any, List

class MetricsSummaryFrame(BaseModel):
    camera_id: str
    timestamp: datetime
    occupancy_count: int

    class Config:
        from_attributes = True

class HeatmapCoordinate(BaseModel):
    x: int
    y: int

class RealtimeHeatmapResponse(BaseModel):
    camera_id: str
    coordinates: List[HeatmapCoordinate]