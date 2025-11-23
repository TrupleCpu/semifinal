from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token
from repositories.user_repository import UserRepository
from models.user_model import User
from extensions import db

class AuthService:

    @staticmethod
    def register(username, password):
        if UserRepository.find_by_username(username):
            return None, "Username already exists"
        
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')

        user = User(username=username, password=hashed_password)

        UserRepository.save(user, db)
        return user, None
    
    @staticmethod
    def login(username, password):
        user = UserRepository.find_by_username(username)

        if not user:
            return None, "User not found"
        
        if not check_password_hash(user.password, password):
            return None, "Invalid credentials"
        
        token = create_access_token(identity=str(user.id))

        return {
            "username": user.username,
            "token": token
        }, None