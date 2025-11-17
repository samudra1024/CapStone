from fastapi import FastAPI
from .api import router as api_router
from .monitoring import setup_metrics

app = FastAPI(title="Capstone Prediction API")
app.include_router(api_router)

# metrics setup
setup_metrics(app)

@app.get("/health")
async def health():
    return {"status": "ok"}
