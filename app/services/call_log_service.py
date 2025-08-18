from sqlalchemy.orm import Session
from sqlalchemy import func
from ..models.call_log import CallLog
from ..schemas.call_log import CallCreate
from ..utils.security import phone_hash

def create_call(db: Session, body: CallCreate) -> CallLog:
    row = CallLog(
        phoneHash=phone_hash(body.phone),
        callDate=body.callDate,
        totalSeconds=body.totalSeconds,
        riskScore=body.riskScore,
        fraudType=body.fraudType,
        keywords=body.keywords,
        audioUrl=body.audioUrl
    )
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

def get_call(db: Session, call_id: int) -> CallLog | None:
    return db.query(CallLog).filter(CallLog.id == call_id).first()

def list_calls(
    db: Session,
    phone: str | None = None,   # 원문 전화번호 → 서버에서 해시 변환 후 검색
    q: str | None = None,       # 키워드 검색
    from_date: str | None = None,
    to_date: str | None = None,
    page: int = 1, size: int = 20
):
    query = db.query(CallLog)

    if phone:
        query = query.filter(CallLog.phoneHash == phone_hash(phone))
    if from_date:
        query = query.filter(CallLog.callDate >= from_date)
    if to_date:
        query = query.filter(CallLog.callDate <= to_date)
    if q:
        # SQLite 호환을 위해 느슨한 LIKE 검색
        query = query.filter(func.json_extract(CallLog.keywords, '$').like(f'%{q}%'))

    total = query.count()
    items = (query.order_by(CallLog.id.desc())
                  .offset((page-1)*size)
                  .limit(size)
                  .all())
    return {"total": total, "items": items}
