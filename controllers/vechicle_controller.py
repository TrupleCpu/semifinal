from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.vehicle_history_model import VehicleHistory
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
            return jsonify({'message': 'Entry or details must be provided'}), 400
        
        new_entry = VehicleHistory(maintenance_entry=entry, maintenance_details=details, user_id=user_id)
        db.session.add(new_entry)
        db.session.commit()

        return jsonify({
            'message': 'New maintenance entry added!',
            'maintenance entry': entry,
            'details': details
        }), 201
    
    except Exception as e:
        return jsonify({'message': str(e)}), 500
    

@vechicleHistory_bp.route('/view', methods=['GET'])
@jwt_required()
def view():
    try:
        user_id = int(get_jwt_identity())

        histories = VehicleHistory.query.filter_by(user_id=user_id).all()

        if not histories:
            return jsonify({'message': 'No vehicle history found'}), 404
        
        history_list = []

        for history in histories:
            history_list.append({
                'id': history.id,
                'entry': history.maintenance_entry,
                'details': history.maintenance_details,
                'created_at': history.created_at.isoformat(),
                'updated_at': history.updated_at.isoformat()
            })
        
        return jsonify({
            'success': True,
            'message': 'Vehicle Maintenance History',
            'histories': history_list
        })
    
    except Exception as e:
        return jsonify({'message': str(e)}), 500

@vechicleHistory_bp.route('/delete/<int:id>', methods=['DELETE'])
@jwt_required()
def delete(id):
    try:
        user_id = int(get_jwt_identity())

        maintenance_history = VehicleHistory.query.filter_by(id=id, user_id=user_id).first()

        if not maintenance_history:
            return jsonify({'message': 'entry not found'}), 404
        
        db.session.delete(maintenance_history)
        db.session.commit()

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
        user_id = int(get_jwt_identity)

        maintenance_history = VehicleHistory.query.filter_by(id=id, user_id=user_id).first()

        if not maintenance_history:
            return jsonify({'message': 'entry not found'}), 404
        
        