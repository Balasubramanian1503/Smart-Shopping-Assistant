import json
from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Product, Category, User, Order
from app.services.analytics_service import get_admin_dashboard_stats
from app.utils.auth_middleware import token_required, admin_required

admin_bp = Blueprint('admin_bp', __name__)

@admin_bp.route('/admin/analytics', methods=['GET'])
@token_required
@admin_required
def get_analytics(current_user):
    stats = get_admin_dashboard_stats()
    return jsonify(stats), 200

# Products CRUD
@admin_bp.route('/admin/products', methods=['POST'])
@token_required
@admin_required
def create_product(current_user):
    data = request.get_json() or {}
    name = data.get('name')
    category = data.get('category')
    brand = data.get('brand')
    price = data.get('price')

    if not name or not category or not brand or price is None:
        return jsonify({'message': 'Name, category, brand, and price are required'}), 400

    specs_str = json.dumps(data.get('specifications', {})) if isinstance(data.get('specifications'), dict) else data.get('specifications', '')

    new_prod = Product(
        name=name,
        description=data.get('description', ''),
        category=category,
        brand=brand,
        price=float(price),
        discount=float(data.get('discount', 0.0)),
        rating=float(data.get('rating', 4.0)),
        stock=int(data.get('stock', 50)),
        image_url=data.get('image_url', 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500'),
        specifications=specs_str
    )
    db_session.add(new_prod)
    db_session.commit()
    return jsonify({'message': 'Product created successfully', 'product': new_prod.to_dict()}), 201

@admin_bp.route('/admin/products/<int:product_id>', methods=['PUT'])
@token_required
@admin_required
def update_product(current_user, product_id):
    product = db_session.query(Product).filter(Product.id == product_id).first()
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    data = request.get_json() or {}
    for field in ['name', 'description', 'category', 'brand', 'image_url']:
        if field in data:
            setattr(product, field, data[field])

    for float_field in ['price', 'discount', 'rating']:
        if float_field in data:
            setattr(product, float_field, float(data[float_field]))

    if 'stock' in data:
        product.stock = int(data['stock'])

    if 'specifications' in data:
        specs = data['specifications']
        product.specifications = json.dumps(specs) if isinstance(specs, dict) else str(specs)

    db_session.commit()
    return jsonify({'message': 'Product updated successfully', 'product': product.to_dict()}), 200

@admin_bp.route('/admin/products/<int:product_id>', methods=['DELETE'])
@token_required
@admin_required
def delete_product(current_user, product_id):
    product = db_session.query(Product).filter(Product.id == product_id).first()
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    db_session.delete(product)
    db_session.commit()
    return jsonify({'message': 'Product deleted successfully'}), 200

# Category Management
@admin_bp.route('/admin/categories', methods=['POST'])
@token_required
@admin_required
def create_category(current_user):
    data = request.get_json() or {}
    name = data.get('name')
    if not name:
        return jsonify({'message': 'Category name required'}), 400

    cat = Category(name=name)
    db_session.add(cat)
    db_session.commit()
    return jsonify({'message': 'Category created', 'category': cat.to_dict()}), 201

# User Management
@admin_bp.route('/admin/users', methods=['GET'])
@token_required
@admin_required
def get_users(current_user):
    users = db_session.query(User).all()
    return jsonify([u.to_dict() for u in users]), 200

@admin_bp.route('/admin/users/<int:user_id>/role', methods=['PUT'])
@token_required
@admin_required
def update_user_role(current_user, user_id):
    data = request.get_json() or {}
    new_role = data.get('role')
    if not new_role or new_role not in ['CUSTOMER', 'ADMIN']:
        return jsonify({'message': 'Invalid role'}), 400

    user = db_session.query(User).filter(User.id == user_id).first()
    if not user:
        return jsonify({'message': 'User not found'}), 404

    user.role = new_role
    db_session.commit()
    return jsonify({'message': 'User role updated', 'user': user.to_dict()}), 200

# Orders Management
@admin_bp.route('/admin/orders', methods=['GET'])
@token_required
@admin_required
def get_all_orders(current_user):
    orders = db_session.query(Order).order_by(Order.created_at.desc()).all()
    return jsonify([o.to_dict() for o in orders]), 200

@admin_bp.route('/admin/orders/<int:order_id>/status', methods=['PUT'])
@token_required
@admin_required
def update_order_status(current_user, order_id):
    data = request.get_json() or {}
    new_status = data.get('status')
    if not new_status:
        return jsonify({'message': 'Status is required'}), 400

    order = db_session.query(Order).filter(Order.id == order_id).first()
    if not order:
        return jsonify({'message': 'Order not found'}), 404

    order.status = new_status
    db_session.commit()
    return jsonify({'message': 'Order status updated', 'order': order.to_dict()}), 200
