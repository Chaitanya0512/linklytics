from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.click import Click


def record_click(
    db: Session,
    url_id: int,
    referrer: str | None = None
):
    new_click = Click(
        url_id=url_id,
        referrer=referrer
    )

    db.add(new_click)
    db.commit()
    db.refresh(new_click)

    return new_click


def get_total_clicks(db: Session, url_id: int):
    return (
        db.query(func.count(Click.id))
        .filter(Click.url_id == url_id)
        .scalar()
    )

def get_daily_clicks(db: Session, url_id: int):
    return (
        db.query(
            func.date(Click.clicked_at).label("date"),
            func.count(Click.id).label("clicks")
        )
        .filter(Click.url_id == url_id)
        .group_by(func.date(Click.clicked_at))
        .order_by(func.date(Click.clicked_at))
        .all()
    )
