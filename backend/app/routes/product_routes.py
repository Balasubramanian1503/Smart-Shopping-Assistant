from flask import Blueprint, request, jsonify
from sqlalchemy import or_
from app.db import db_session
from app.models import Product, Category, Review
from app.services.sentiment_analyzer import get_product_sentiment_summary

product_bp = Blueprint('product_bp', __name__)

@product_bp.route('/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    brand = request.args.get('brand')
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    min_rating = request.args.get('min_rating', type=float)
    search_query = request.args.get('search')
    sort_by = request.args.get('sort_by') # price_asc, price_desc, rating_desc, latest

    query = db_session.query(Product)

    if category and category.lower() != 'all':
        query = query.filter(Product.category.ilike(f"%{category}%"))

    if brand and brand.lower() != 'all':
        query = query.filter(Product.brand.ilike(f"%{brand}%"))

    if min_price is not None:
        query = query.filter(Product.price >= min_price)

    if max_price is not None:
        query = query.filter(Product.price <= max_price)

    if min_rating is not None:
        query = query.filter(Product.rating >= min_rating)

    if search_query:
        s = f"%{search_query}%"
        query = query.filter(
            or_(
                Product.name.ilike(s),
                Product.description.ilike(s),
                Product.brand.ilike(s),
                Product.category.ilike(s),
                Product.specifications.ilike(s)
            )
        )

    if sort_by == 'price_asc':
        query = query.order_by(Product.price.asc())
    elif sort_by == 'price_desc':
        query = query.order_by(Product.price.desc())
    elif sort_by == 'rating_desc':
        query = query.order_by(Product.rating.desc())
    else:
        query = query.order_by(Product.id.desc())

    products = query.all()
    return jsonify([p.to_dict() for p in products]), 200

@product_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product_detail(product_id):
    product = db_session.query(Product).filter(Product.id == product_id).first()
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    prod_dict = product.to_dict()
    
    # Get reviews and sentiment analysis
    reviews = db_session.query(Review).filter(Review.product_id == product_id).order_by(Review.created_at.desc()).all()
    prod_dict['reviews'] = [r.to_dict() for r in reviews]
    prod_dict['sentiment_summary'] = get_product_sentiment_summary(reviews)

    return jsonify(prod_dict), 200

@product_bp.route('/categories', methods=['GET'])
def get_categories():
    categories = db_session.query(Category).all()
    if not categories:
        # Fallback list from products distinct categories
        cat_names = db_session.query(Product.category).distinct().all()
        return jsonify([{'id': idx+1, 'name': c[0]} for idx, c in enumerate(cat_names)]), 200
    return jsonify([c.to_dict() for c in categories]), 200

@product_bp.route('/brands', methods=['GET'])
def get_brands():
    brands = db_session.query(Product.brand).distinct().all()
    brand_list = sorted([b[0] for b in brands if b[0]])
    return jsonify(brand_list), 200
