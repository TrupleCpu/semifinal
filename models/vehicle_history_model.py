from extensions import db 
from datetime import datetime, timezone, timedelta

PH_TIME = timezone(timedelta(hours=8))

class VehicleHistory(db.Model):
    __tablename__ = 'vehicles'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    maintenance_entry = db.Column(db.String(255), nullable=False)
    maintenance_details = db.Column(db.String(255), nullable=False)

    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)

    created_at = db.Column(db.DateTime, default=datetime.now(PH_TIME), nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.now(PH_TIME), onupdate=datetime.now(PH_TIME), nullable=False)
