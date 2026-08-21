from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Review, Product
from app.services.sentiment_analyzer import analyze_sentiment, get_product_sentiment_summary
from app.utils.auth_middleware import token_required

review_bp = Blueprint('review_bp', __name__)

@review_bp.route('/reviews/add', methods=['POST'])
@token_required
def add_review(current_user):
    data = request.get_json() or {}
    product_id = data.get('product_id')
    rating = data.get('rating')
    comment = data.get('comment', '').strip()

    if not product_id or not rating or not comment:
        return jsonify({'message': 'Product ID, rating, and comment are required'}), 400

    product = db_session.query(Product).filter(Product.id == product_id).first()
    if not product:
        return jsonify({'message': 'Product not found'}), 404

    # Perform sentiment analysis
    sentiment_label = analyze_sentiment(comment)

    review = Review(
        product_id=product_id,
        user_id=current_user.id,
        rating=float(rating),
        comment=comment,
        sentiment=sentiment_label
    )
    db_session.add(review)

    # Recalculate average product rating
    all_reviews = db_session.query(Review).filter(Review.product_id == product_id).all()
    all_reviews.append(review)
    avg_rating = sum(r.rating for r in all_reviews) / float(len(all_reviews))
    product.rating = round(avg_rating, 1)

    db_session.commit()

    return jsonify({
        'message': 'Review submitted successfully',
        'review': review.to_dict(),
        'sentiment_summary': get_product_sentiment_summary(all_reviews)
    }), 201

@review_bp.route('/reviews/product/<int:product_id>', methods=['GET'])
def get_product_reviews(product_id):
    reviews = db_session.query(Review).filter(Review.product_id == product_id).order_by(Review.created_at.desc()).all()
    summary = get_product_sentiment_summary(reviews)
    return jsonify({
        'reviews': [r.to_dict() for r in reviews],
        'sentiment_summary': summary
    }), 200
