from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.services.url_service import get_url_by_code
from app.services.analytics_service import record_click


router = APIRouter(tags=["Redirect"])


@router.get("/{code}")
def redirect_url(
    code: str,
    request: Request,
    db: Session = Depends(get_db)
):
    url = get_url_by_code(db, code)

    if not url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found"
        )

    referrer = request.headers.get("referer")

    record_click(
        db=db,
        url_id=url.id,
        referrer=referrer
    )

    return RedirectResponse(
        url=url.original_url,
        status_code=302
    )
