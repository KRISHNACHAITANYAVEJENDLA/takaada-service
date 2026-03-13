from fastapi import FastAPI
from .database import Base, engine
from .routes import sync, insights

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Takaada Integration Service")

app.include_router(sync.router)
app.include_router(insights.router)

@app.get("/")
def root():
    return {"service": "Takaada Integration API", "status": "running"}