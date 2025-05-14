from flask import Flask
from flask import Blueprint, render_template
from Config import Config
from flask_login import LoginManager
from models.data_classes import User
from models.database import Database
from flask_jwt_extended import JWTManager


db = Database()

def create_app():
    app = Flask(__name__)
    app.config.from_object("Config.Config")

    jwt=JWTManager(app) #needed for api

    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    from .main.routes import main_bp
    from .reports.routes import reports_bp
    from .appointments.routes import appointments_bp
    from .admin.routes import admin_bp
    from .auth.routes import auth_bp
    from .products.routes import products_bp
    from .api.routes import api_bp

    @login_manager.user_loader
    def load_user(user_id):
        return db.get_user_by_id(user_id)

    app.register_blueprint(main_bp)
    app.register_blueprint(reports_bp)
    app.register_blueprint(appointments_bp)
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(auth_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(api_bp, url_prefix="/api")

    return app  