from fastapi import FastAPI
from app.api.ingest import router as ingest_router
from app.database.database import engine
from app.models.models import Base
from app.api.browse import router as browse_router
from app.api.version import router as version_router
from app.api.selection import router as selection_router
from app.api.generate import router as generate_router
from app.api.staleness import router as staleness_router
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Tri9T AI Backend",
    version="1.0.0"
)
app.include_router(ingest_router)
app.include_router(browse_router)
app.include_router(version_router)
app.include_router(selection_router)
app.include_router(generate_router)
app.include_router(staleness_router)
@app.get("/")
def home():
    return {
        "message": "Backend Running Successfully"
    }