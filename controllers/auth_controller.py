from flask import Blueprint, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

from datetime import timedelta
from models.user_model import User
from extensions import db

auth_bp = Blueprint('auth_bp', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()
        username = data.get('username')
        password = data.get('password')

        if not username or not password:
            return jsonify({'message': 'username/password is empty'}), 400
        
        if User.query.filter_by(username=username).first():
            return jsonify({'message': 'Username already exist'}), 400
        
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()

        return jsonify({
            'message': "User created successfully"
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
        
        user = User.query.filter_by(username=username).first()

        if not user:
            return jsonify({'message': 'User not found'}), 404
        
        if user and check_password_hash(user.password, password):

            token = create_access_token(identity=str(user.id))
            return jsonify({
                "success": True,
                "message": "Login Successfull",
                "username": username,
                "token": token,
                
            })
        
        return jsonify({
            "success": False,
            "message": "Invalid Credentials"
        }), 401
   except Exception as e:
        return jsonify({'message': str(e)}), 500


    

        
        