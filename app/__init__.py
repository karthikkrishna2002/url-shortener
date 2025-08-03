from flask import Flask
from app.routes import api
from app.exceptions import register_error_handlers

def create_app():
    app = Flask(__name__)
    app.register_blueprint(api)
    register_error_handlers(app)
    return app
