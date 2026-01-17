from flask import Flask
from flask_sqlalchemy import SQLAlchemy
import os

db = SQLAlchemy()


def create_app():
    app = Flask(__name__)

    # Configurações básicas
    app.config["SECRET_KEY"] = "58f4-6f5e-8f64-d5f4-e84f-d5f4-8ef4-4f8e"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///../instance/portaluni.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    # Inicializa extensões
    db.init_app(app)

    # Importa e registra blueprints
    from .routes.main_routes import main_bp
    from .routes.search_routes import search_bp
    from .routes.university_routes import university_bp
    from .routes.news_routes import news_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(search_bp)
    app.register_blueprint(university_bp)
    app.register_blueprint(news_bp)

    # Cria banco se não existir
    with app.app_context():
        db.create_all()

    return app
