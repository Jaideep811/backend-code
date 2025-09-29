from flask import Flask
from flask_cors import CORS
from routes.booking_routes import booking_bp
from models import db
import config

def create_app():
    app = Flask(__name__)
    app.config.from_object(config.Config)
    db.init_app(app)
    CORS(app)  # Allow requests from frontend during local dev
    app.register_blueprint(booking_bp, url_prefix='/api')
    @app.route('/health')
    def health():
        return {'status':'ok'}
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
