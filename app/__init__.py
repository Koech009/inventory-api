from flask import Flask
from .extensions import db, jwt
from config import Config


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    jwt.init_app(app)

    # register routes
    from .routes.auth_routes import auth_bp
    from .routes.product_routes import product_bp

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(product_bp, url_prefix="/products")

    return app
