# alert_store.py
from sqlalchemy.orm import Session
from models import Alert
from schemas import AlertCreate

def create_alert(db: Session, alert: AlertCreate):
    db_alert = Alert(**alert.dict())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    return db_alert

def get_recent_alerts(db: Session, limit: int = 10):
    return db.query(Alert).order_by(Alert.created_at.desc()).limit(limit).all()