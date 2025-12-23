# app.py
from flask import Flask
from config import Config
from extensions import db

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # init extensions
    db.init_app(app)

    # register blueprints here (import inside function to avoid circular imports)
    from api.vendors import vendors_bp
    app.register_blueprint(vendors_bp, url_prefix='/api')

    # import models so SQLAlchemy knows about them (only needed if you rely on metadata / migrations)
    with app.app_context():
        # import models to ensure they are registered with SQLAlchemy
        import models  # this triggers models/__init__.py which imports model classes

        # Optionally create tables for development (comment out in production)
        # db.create_all()

    # simple health route
    @app.route('/')
    def index():
        return {'status': 'ok'}

    return app

if __name__ == '__main__':
    # running directly -- create app and run
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
