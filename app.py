from flask import Flask, jsonify
from extensions import db
from config import Config
from flask_jwt_extended import JWTManager

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

jwt = JWTManager(app)

@jwt.unauthorized_loader
def custom_unauthorized_response(error):
    return jsonify({
        "success": False,
        "message": "Unauthorized access"
    }), 401

def handle_jwt_error(error):
    return jsonify({
        "success": False,
        "message": "Unauthorized access"
    }), 401

from controllers.auth_controller import auth_bp
from controllers.vechicle_controller import vechicleHistory_bp

app.register_blueprint(auth_bp)
app.register_blueprint(vechicleHistory_bp)

with app.app_context():
    db.create_all()


if __name__ == '__main__':
    app.run(debug=True)