from flask import Flask

def create_app():
    app = Flask(__name__)


    app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024

    from .routes import init_routes
    init_routes(app)

    return app 

