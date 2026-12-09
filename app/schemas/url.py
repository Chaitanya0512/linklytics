from datetime import datetime, date

from pydantic import BaseModel, ConfigDict, HttpUrl


class URLCreate(BaseModel):
    original_url: HttpUrl


class URLResponse(BaseModel):
    id: int
    original_url: str
    short_code: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class DailyClickResponse(BaseModel):
    date: date
    clicks: int


class URLStatsResponse(BaseModel):
    short_code: str
    original_url: str
    total_clicks: int
    daily_clicks: list[DailyClickResponse]
