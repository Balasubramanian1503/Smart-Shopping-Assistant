from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Cart, Product
from app.utils.auth_middleware import token_required

cart_bp = Blueprint('cart_bp', __name__)

@cart_bp.route('/cart', methods=['GET'])
@token_required
def get_cart(current_user):
    items = db_session.query(Cart).filter(Cart.user_id == current_user.id).all()
    cart_list = [item.to_dict() for item in items]
    subtotal = sum(item['product']['discounted_price'] * item['quantity'] for item in cart_list if item.get('product'))
    return jsonify({
        'items': cart_list,
        'subtotal': round(subtotal, 2),
        'item_count': sum(item['quantity'] for item in cart_list)
    }), 200

@cart_bp.route('/cart/add', methods=['POST'])
@token_required
def add_to_cart(current_user):
    data = request.get_json() or {}
    product_id = data.get('product_id')
    quantity = data.get('quantity', 1)

    if not product_id:
        return jsonify({'message': 'product_id is required'}), 400

    product = db_session.query(Product).filter(Product.id == product_id).first()
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    existing_item = db_session.query(Cart).filter(
        Cart.user_id == current_user.id,
        Cart.product_id == product_id
    ).first()

    if existing_item:
        existing_item.quantity += quantity
    else:
        new_item = Cart(user_id=current_user.id, product_id=product_id, quantity=quantity)
        db_session.add(new_item)

    db_session.commit()
    return jsonify({'message': f'Added {product.name} to cart'}), 200

@cart_bp.route('/cart/update', methods=['PUT'])
@token_required
def update_cart_quantity(current_user):
    data = request.get_json() or {}
    cart_id = data.get('cart_id')
    quantity = data.get('quantity')

    if not cart_id or quantity is None:
        return jsonify({'message': 'cart_id and quantity are required'}), 400

    item = db_session.query(Cart).filter(Cart.id == cart_id, Cart.user_id == current_user.id).first()
    if not item:
        return jsonify({'message': 'Cart item not found'}), 404

    if quantity <= 0:
        db_session.delete(item)
    else:
        item.quantity = quantity

    db_session.commit()
    return jsonify({'message': 'Cart updated successfully'}), 200

@cart_bp.route('/cart/remove/<int:cart_id>', methods=['DELETE'])
@token_required
def remove_from_cart(current_user, cart_id):
    item = db_session.query(Cart).filter(Cart.id == cart_id, Cart.user_id == current_user.id).first()
    if not item:
        return jsonify({'message': 'Cart item not found'}), 404

    db_session.delete(item)
    db_session.commit()
    return jsonify({'message': 'Item removed from cart'}), 200

@cart_bp.route('/cart/clear', methods=['DELETE'])
@token_required
def clear_cart(current_user):
    db_session.query(Cart).filter(Cart.user_id == current_user.id).delete()
    db_session.commit()
    return jsonify({'message': 'Cart cleared'}), 200
