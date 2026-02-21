from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Request, Item


def get_summary_metrics(db: Session):
    total_requests = db.query(func.count(Request.id)).scalar()

    avg_conf = db.query(func.avg(Request.avg_conf)).scalar()

    total_items = db.query(func.count(Item.id)).scalar()

    auto_count = db.query(func.count(Item.id)).filter(
        Item.status == "auto_approve"
    ).scalar()

    manual_count = db.query(func.count(Item.id)).filter(
        Item.status == "manual_review"
    ).scalar()

    auto_ratio = auto_count / total_items if total_items else 0
    manual_ratio = manual_count / total_items if total_items else 0

    return {
        "total_requests": total_requests,
        "avg_conf": avg_conf,
        "auto_ratio": auto_ratio,
        "manual_ratio": manual_ratio
    }

def get_error_tag_distribution(db: Session):
    rows = db.query(Item.error_tags, func.count(Item.id)) \
             .filter(Item.error_tags != None) \
             .group_by(Item.error_tags) \
             .all()

    result = {}
    for tag, count in rows:
        result[tag] = count

    return result

def get_manual_review_items(db: Session, limit: int = 50):
    rows = db.query(Item) \
             .filter(Item.status == "manual_review") \
             .limit(limit) \
             .all()

    result = []
    for row in rows:
        result.append({
            "item_id": row.id,
            "text": row.text,
            "conf": row.conf,
            "error_tags": row.error_tags
        })

    return result