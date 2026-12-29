import os
from datetime import datetime, timezone
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, HttpUrl, Field

app = FastAPI(title="Avni Publishing", version="0.1.0")

class PublishRequest(BaseModel):
    caption: str = Field(default="", max_length=2200)
    media_url: HttpUrl
    publish_at: datetime
    platform: str = "instagram"
    ai_generated: bool = True

@app.get("/health")
def health():
    return {
        "status": "ok",
        "service": "avni-publishing",
        "metricool_configured": bool(os.getenv("METRICOOL_USER_TOKEN")),
        "dropbox_configured": bool(os.getenv("DROPBOX_ACCESS_TOKEN")),
    }

@app.post("/publish")
def publish(request: PublishRequest):
    if request.platform.lower() != "instagram":
        raise HTTPException(status_code=400, detail="Only Instagram is currently supported.")
    if not os.getenv("METRICOOL_USER_TOKEN"):
        raise HTTPException(
            status_code=503,
            detail="Metricool API credentials are not configured. Add METRICOOL_USER_TOKEN in Railway variables."
        )
    raise HTTPException(
        status_code=501,
        detail="Metricool publishing adapter is not enabled yet. Configure and verify the Metricool API integration before accepting publish jobs."
    )

@app.get("/")
def root():
    return {"service": "Avni Publishing", "health": "/health"}
