from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Wishlist, Product
from app.utils.auth_middleware import token_required

wishlist_bp = Blueprint('wishlist_bp', __name__)

@wishlist_bp.route('/wishlist', methods=['GET'])
@token_required
def get_wishlist(current_user):
    items = db_session.query(Wishlist).filter(Wishlist.user_id == current_user.id).all()
    return jsonify([item.to_dict() for item in items]), 200

@wishlist_bp.route('/wishlist/toggle', methods=['POST'])
@token_required
def toggle_wishlist(current_user):
    data = request.get_json() or {}
    product_id = data.get('product_id')

    if not product_id:
        return jsonify({'message': 'product_id is required'}), 400

    existing = db_session.query(Wishlist).filter(
        Wishlist.user_id == current_user.id,
        Wishlist.product_id == product_id
    ).first()

    if existing:
        db_session.delete(existing)
        db_session.commit()
        return jsonify({'message': 'Removed from wishlist', 'is_in_wishlist': False}), 200
    else:
        new_item = Wishlist(user_id=current_user.id, product_id=product_id)
        db_session.add(new_item)
        db_session.commit()
        return jsonify({'message': 'Added to wishlist', 'is_in_wishlist': True}), 200
