from repositories.vehicle_history_repository import VehicleHistoryRepository

class VehicleHistoryService:

    @staticmethod
    def add_history(entry, details, user_id):
        if not entry or not details:
            return None, "Entry or details must be provided"
        
        history = VehicleHistoryRepository.create(entry, details, user_id)
        return history, None

    @staticmethod
    def view_history(user_id):
        histories = VehicleHistoryRepository.get_all_by_user(user_id)
        if not histories:
            return None, "No vehicle history found"
        
        return histories, None
    
    @staticmethod
    def delete_history(id, user_id):
        history = VehicleHistoryRepository.get_by_id_and_user(id, user_id)
        if not history:
            return None, "Entry not found"
        
        VehicleHistoryRepository.delete(history)
        return True, None
    
    def update_history(id, user_id, entry, details):
        history = VehicleHistoryRepository.get_by_id_and_user(id, user_id)
        if not history:
            return None, "Entry not found"
        
        if entry:
            history.maintenance_entry = entry
        
        if details:
            history.maintenance_details = details
        
        VehicleHistoryRepository.save()
        return history, None