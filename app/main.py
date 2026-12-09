from fastapi import FastAPI

from app.routes.urls import router as url_router
from app.routes.redirect import router as redirect_router
from app.routes.analytics import router as analytics_router


app = FastAPI(
    title="Linklytics API",
    description="URL Shortener and Analytics Platform",
    version="1.0.0"
)

app.include_router(url_router)
app.include_router(analytics_router)


@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(redirect_router)
