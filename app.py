from flask import Flask, app, jsonify
from flask_cors import CORS

from config import Config
from database import db

from routes.places import places_bp
from routes.trips import trips_bp

from routes.auth import auth_bp

from routes.ai import ai_bp

from routes.safety import safety_bp

from flask_jwt_extended import JWTManager

def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    app.config["JWT_SECRET_KEY"] = "change-this-to-a-random-secret-key"

    JWTManager(app)

    CORS(app)

    db.init_app(app)

    app.register_blueprint(places_bp)
    app.register_blueprint(trips_bp)

    app.register_blueprint(safety_bp)
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(ai_bp)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():

        return jsonify({
            "message": "Trip Planner Backend is running",
            "status": "success"
        })

    @app.route("/health")
    def health():

        return jsonify({
            "status": "healthy"
        })

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )