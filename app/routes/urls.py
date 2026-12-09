from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.url import URLCreate, URLResponse
from app.services.url_service import (
    create_short_url,
    get_all_urls,
    delete_url
)


router = APIRouter(
    prefix="/api/v1/urls",
    tags=["URLs"]
)


@router.post(
    "/",
    response_model=URLResponse,
    status_code=status.HTTP_201_CREATED
)
def create_url(
    payload: URLCreate,
    db: Session = Depends(get_db)
):
    new_url = create_short_url(
        db=db,
        original_url=str(payload.original_url)
    )

    return new_url


@router.get("/", response_model=list[URLResponse])
def list_urls(
    db: Session = Depends(get_db)
):
    return get_all_urls(db)


@router.delete("/{code}")
def remove_url(
    code: str,
    db: Session = Depends(get_db)
):
    deleted_url = delete_url(db, code)

    if not deleted_url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    return {
        "message": "URL deleted successfully",
        "short_code": deleted_url.short_code
    }
