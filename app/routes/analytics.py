
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.url import URLStatsResponse, DailyClickResponse
from app.services.url_service import get_url_by_code
from app.services.analytics_service import (
    get_total_clicks,
    get_daily_clicks
)


router = APIRouter(
    prefix="/api/v1/urls",
    tags=["Analytics"]
)


@router.get("/{code}/stats", response_model=URLStatsResponse)
def get_url_analytics(
    code: str,
    db: Session = Depends(get_db)
):
    url = get_url_by_code(db, code)

    if not url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    total_clicks = get_total_clicks(db, url.id)

    daily_results = get_daily_clicks(db, url.id)

    daily_clicks = [
        DailyClickResponse(date=date, clicks=clicks)
        for date, clicks in daily_results
    ]

    return URLStatsResponse(
        short_code=url.short_code,
        original_url=url.original_url,
        total_clicks=total_clicks,
        daily_clicks=daily_clicks
    )
