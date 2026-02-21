from fastapi import FastAPI
from sqlalchemy.orm import Session
from .db import engine, SessionLocal, Base
from .models import Request, Item
from pydantic import BaseModel
from typing import List
from .monitoring import get_summary_metrics
from .monitoring import get_error_tag_distribution
from .monitoring import get_manual_review_items
from .models import Request, Item, Review

Base.metadata.create_all(bind=engine)

app = FastAPI()

# Project 2 JSON 구조 간소화 모델
class ItemSchema(BaseModel):
    text: str
    conf: float
    status: str
    error_tags: str | None = None

class OcrResultSchema(BaseModel):
    request_id: str
    file_name: str
    avg_conf: float
    items: List[ItemSchema]


@app.post("/ingest")
def ingest(result: OcrResultSchema):
    db: Session = SessionLocal()

    db_request = Request(
        request_id=result.request_id,
        file_name=result.file_name,
        avg_conf=result.avg_conf
    )
    db.add(db_request)
    db.commit()
    db.refresh(db_request)

    for item in result.items:
        db_item = Item(
            request_id=db_request.id,
            text=item.text,
            conf=item.conf,
            status=item.status,
            error_tags=item.error_tags
        )
        db.add(db_item)

    db.commit()
    db.close()

    return {"message": "Stored successfully"}

@app.get("/metrics/summary")
def metrics_summary():
    db = SessionLocal()
    result = get_summary_metrics(db)
    db.close()
    return result

@app.get("/metrics/error-tags")
def metrics_error_tags():
    db = SessionLocal()
    result = get_error_tag_distribution(db)
    db.close()
    return result

@app.get("/issues/manual-review")
def manual_review_queue(limit: int = 50):
    db = SessionLocal()
    result = get_manual_review_items(db, limit)
    db.close()
    return result

class ReviewSchema(BaseModel):
    item_id: int
    corrected_text: str
    reviewer: str
    reason_tag: str | None = None


@app.post("/review")
def submit_review(review: ReviewSchema):
    db = SessionLocal()

    # review 저장
    db_review = Review(
        item_id=review.item_id,
        corrected_text=review.corrected_text,
        reviewer=review.reviewer,
        reason_tag=review.reason_tag
    )
    db.add(db_review)

    # item status를 auto_approve로 변경 (개선 루프 반영)
    item = db.query(Item).filter(Item.id == review.item_id).first()
    if item:
        item.status = "auto_approve"

    db.commit()
    db.close()

    return {"message": "Review stored and status updated"}