from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from app.db import init_db, db_session
from app.routes.auth_routes import auth_bp
from app.routes.product_routes import product_bp
from app.routes.cart_routes import cart_bp
from app.routes.wishlist_routes import wishlist_bp
from app.routes.order_routes import order_bp
from app.routes.chat_routes import chat_bp
from app.routes.review_routes import review_bp
from app.routes.admin_routes import admin_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    # Enable CORS for all routes (Vite frontend on 5173 / 3000)
    CORS(app, resources={r"/api/*": {"origins": "*"}})

    # Initialize Database Tables
    with app.app_context():
        init_db()

    # Teardown session context
    @app.teardown_appcontext
    def shutdown_session(exception=None):
        db_session.remove()

    # Register Blueprints
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(product_bp, url_prefix='/api')
    app.register_blueprint(cart_bp, url_prefix='/api')
    app.register_blueprint(wishlist_bp, url_prefix='/api')
    app.register_blueprint(order_bp, url_prefix='/api')
    app.register_blueprint(chat_bp, url_prefix='/api')
    app.register_blueprint(review_bp, url_prefix='/api')
    app.register_blueprint(admin_bp, url_prefix='/api')

    @app.route('/api/health', methods=['GET'])
    def health_check():
        return jsonify({
            'status': 'healthy',
            'app': 'AI-Powered Smart Shopping Assistant API',
            'version': '1.0.0'
        }), 200

    return app
