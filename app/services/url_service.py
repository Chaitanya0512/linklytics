from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from app.models.url import URL
from app.utils.short_code import generate_short_code


def create_short_url(db: Session, original_url: str):
    max_attempts = 5

    for attempt in range(max_attempts):
        short_code = generate_short_code()

        new_url = URL(
            original_url=original_url,
            short_code=short_code
        )

        try:
            db.add(new_url)
            db.commit()
            db.refresh(new_url)

            return new_url

        except IntegrityError as exc:
            db.rollback()

            # PostgreSQL unique-constraint violation
            if getattr(exc.orig, "pgcode", None) != "23505":
                raise

            # Retry only if another attempt remains
            if attempt == max_attempts - 1:
                raise

    raise RuntimeError("Unable to generate a unique short code")

def get_url_by_code(db: Session, short_code: str):
    return (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )

def delete_url(db: Session, short_code: str):
    url = get_url_by_code(db, short_code)

    if not url:
        return None

    db.delete(url)
    db.commit()

    return url

def get_all_urls(db: Session):
    return (
        db.query(URL)
        .order_by(URL.created_at.desc())
        .all()
    )
