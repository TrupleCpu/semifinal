from models.vehicle_history_model import VehicleHistory
from extensions import db

class VehicleHistoryRepository:

    @staticmethod
    def create(entry, details, user_id):
        new_history = VehicleHistory(
            maintenance_entry=entry,
            maintenance_details=details,
            user_id=user_id
        )
        db.session.add(new_history)
        db.session.commit()
        return new_history
    
    @staticmethod
    def get_all_by_user(user_id):
        return VehicleHistory.query.filter_by(user_id=user_id).all()
    
    @staticmethod
    def get_by_id_and_user(id, user_id):
        return VehicleHistory.query.filter_by(id=id, user_id=user_id).first()
    
    @staticmethod
    def delete(history):
        db.session.delete(history)
        db.session.commit()

    @staticmethod
    def save():
        db.session.commit()