from models.user_model import User

class UserRepository:

    @staticmethod
    def find_by_username(username):
        return User.query.filter_by(username=username).first()
    
    @staticmethod
    def save(user, db):
        db.session.add(user)
        db.session.commit()