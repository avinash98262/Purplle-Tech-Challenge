from fastapi import FastAPI
from api.routers import analytics
from api.database import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Store Intelligence Core System Platform",
    version="2026.1.0",
    description="Distributed API serving live downstream computer vision engine insights safely"
)

app.include_router(analytics.router)

@app.get("/health")
def health_check():
    return {"status": "HEALTHY"}