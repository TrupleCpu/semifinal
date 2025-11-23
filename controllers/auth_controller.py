from flask import Blueprint, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

from datetime import timedelta
from services.auth_service import AuthService
from extensions import db

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({"message": "username/password is empty"}), 400
        
        user, error = AuthService.register(username.strip(), password.strip())

        if error:
            return jsonify({"message": error}), 400
        
        return jsonify({
            "success": True,
            "message": "User created successfully"
        }), 201
    
    except Exception as e:
        return jsonify({'message': str(e)}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
   try:
        data = request.get_json()

        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({'message': 'username/password is empty'}), 400
        
        result, error = AuthService.login(username.strip(), password.strip())

        if error:
            return jsonify({'message': error}), 401
        
        return jsonify({
            "success": True,
            "message": "Login Successful",
            "username": result["username"],
            "token": result["token"]
        }), 200
   except Exception as e:
        return jsonify({'message': str(e)}), 500


    

        
        