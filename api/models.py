from sqlalchemy import Column, Integer, String, DateTime, JSON
from api.database import Base

class StoreMetricModel(Base):
    __tablename__ = "store_metrics"

    id = Column(Integer, primary_key=True, index=True)
    camera_id = Column(String(50))
    timestamp = Column(DateTime)
    occupancy_count = Column(Integer)
    raw_payload = Column(JSON)