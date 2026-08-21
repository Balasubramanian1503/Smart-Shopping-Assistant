from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Order, OrderItem, Cart, Product
from app.utils.auth_middleware import token_required

order_bp = Blueprint('order_bp', __name__)

@order_bp.route('/orders', methods=['GET'])
@token_required
def get_user_orders(current_user):
    orders = db_session.query(Order).filter(Order.user_id == current_user.id).order_by(Order.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders]), 200

@order_bp.route('/orders/<int:order_id>', methods=['GET'])
@token_required
def get_order_detail(current_user, order_id):
    order = db_session.query(Order).filter(Order.id == order_id).first()
    if not order:
        return jsonify({'message': 'Order not found'}), 404

    if order.user_id != current_user.id and current_user.role != 'ADMIN':
        return jsonify({'message': 'Unauthorized to view this order'}), 403

    return jsonify(order.to_dict()), 200

@order_bp.route('/orders/checkout', methods=['POST'])
@token_required
def checkout_order(current_user):
    data = request.get_json() or {}
    shipping_address = data.get('shipping_address', 'Default Delivery Address, India')

    cart_items = db_session.query(Cart).filter(Cart.user_id == current_user.id).all()
    if not cart_items:
        return jsonify({'message': 'Your cart is empty'}), 400

    total_amount = 0.0
    order_items_data = []

    for item in cart_items:
        product = db_session.query(Product).filter(Product.id == item.product_id).first()
        if not product:
            continue
        
        item_price = product.price * (1 - (product.discount or 0.0) / 100.0)
        item_total = item_price * item.quantity
        total_amount += item_total

        # Decrease stock if available
        if product.stock >= item.quantity:
            product.stock -= item.quantity
        
        order_items_data.append({
            'product_id': product.id,
            'quantity': item.quantity,
            'price': round(item_price, 2)
        })

    new_order = Order(
        user_id=current_user.id,
        total_amount=round(total_amount, 2),
        status='Processing',
        shipping_address=shipping_address
    )
    db_session.add(new_order)
    db_session.flush() # get new_order.id

    for item_dict in order_items_data:
        order_item = OrderItem(
            order_id=new_order.id,
            product_id=item_dict['product_id'],
            quantity=item_dict['quantity'],
            price=item_dict['price']
        )
        db_session.add(order_item)

    # Clear user cart
    db_session.query(Cart).filter(Cart.user_id == current_user.id).delete()
    db_session.commit()

    return jsonify({
        'message': 'Order placed successfully!',
        'order': new_order.to_dict()
    }), 201
