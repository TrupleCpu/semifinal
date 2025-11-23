from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from services.vehicle_services import VehicleHistoryService
from datetime import timezone, timedelta
from extensions import db

vechicleHistory_bp = Blueprint('vehicle_history_bp', __name__)


@vechicleHistory_bp.route('/add', methods=['POST'])
@jwt_required()
def add():
    try:
        data = request.get_json()
        entry = data.get('entry')
        details = data.get('details')
        user_id = int(get_jwt_identity())

        if not entry or not details:
            return jsonify({'message': 'Enry and details are required'}), 400

        history, error = VehicleHistoryService.add_history(entry, details, user_id)

        if error:
            return jsonify({'message': error}), 400

        return jsonify({
            'message': 'New maintenance entry added!',
            'maintenance entry': history.maintenance_entry,
            'details': history.maintenance_details
        }), 201
    
    except Exception as e:
        return jsonify({'message': str(e)}), 500
    

@vechicleHistory_bp.route('/view', methods=['GET'])
@jwt_required()
def view():
    try:
        user_id = int(get_jwt_identity())
        histories, error = VehicleHistoryService.view_history(user_id)

        if error:
            return jsonify({'message': error}), 404
        
        data = []

        for h in histories:


            data.append({
                'id': h.id,
                'entry': h.maintenance_entry,
                'details': h.maintenance_details,
                'created_at': h.created_at.isoformat(),
                'updated_at': h.updated_at.isoformat()
            })
        
        return jsonify({
            'success': True,
            'message': 'Vehicle Maintenance History',
            'histories': data
        })
    
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@vechicleHistory_bp.route('/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete(id):
    try:
        user_id = int(get_jwt_identity())
        deleted, error = VehicleHistoryService.delete_history(id, user_id)

        if error:
            return jsonify({'message': error}), 404
        
        return jsonify({
            'success': True,
            'message': 'Vehicle history entry deleted'
        })

    except Exception as e:
        db.session.rollback()
        return jsonify({'message': str(e)}), 500


@vechicleHistory_bp.route('/update/<int:id>', methods=['PUT'])
@jwt_required()
def update(id):
    try:
        data = request.get_json()
        entry = data.get('entry')
        details = data.get('details')
        user_id = int(get_jwt_identity())

        history, error = VehicleHistoryService.update_history(id, user_id, entry, details)

        if error:
            return jsonify({'message': error}), 404
        

        return jsonify({
            'success': True,
            'message': 'Vehicle maintenance entry updated successfully!',
             'updated_entry': {
                'id': history.id,
                'entry': history.maintenance_entry,
                'details': history.maintenance_details,
                'created_at': history.created_at.isoformat(),
                'updated_at': history.updated_at.isoformat()
            }
        }), 200
    
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': str(e)}), 500
        

        