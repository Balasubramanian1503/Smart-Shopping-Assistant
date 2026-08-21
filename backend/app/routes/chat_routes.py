import uuid
import json
from flask import Blueprint, request, jsonify
from app.db import db_session
from app.models import Product, ChatSession, ChatMessage
from app.ai.query_parser import parse_query
from app.ai.intent_classifier import classify_intent, INTENT_COMPARE, INTENT_CLEAR, INTENT_GREETING
from app.ai.comparison import compare_products
from app.services.recommendation_engine import rank_products_for_query
from app.services.analytics_service import log_search_query
from app.utils.auth_middleware import optional_token

chat_bp = Blueprint('chat_bp', __name__)

@chat_bp.route('/chat', methods=['POST'])
@optional_token
def handle_chat_message(current_user):
    data = request.get_json() or {}
    user_message = data.get('message', '').strip()
    session_token = data.get('session_token')

    if not user_message:
        return jsonify({'message': 'Message text is required'}), 400

    user_id = current_user.id if current_user else None

    # Retrieve or create session
    chat_session = None
    if session_token:
        chat_session = db_session.query(ChatSession).filter(ChatSession.session_token == session_token).first()
    
    if not chat_session:
        session_token = str(uuid.uuid4())
        chat_session = ChatSession(user_id=user_id, session_token=session_token)
        db_session.add(chat_session)
        db_session.commit()

    # Retrieve last filters for context
    previous_filters = None
    if chat_session.last_filters:
        try:
            previous_filters = json.loads(chat_session.last_filters)
        except Exception:
            previous_filters = None

    # Detect Intent
    intent = classify_intent(user_message, has_previous_context=bool(previous_filters))

    # Save User message to DB
    user_msg_rec = ChatMessage(
        session_id=chat_session.id,
        sender='user',
        message=user_message
    )
    db_session.add(user_msg_rec)
    db_session.commit()

    # Handle Intent Variants
    if intent == INTENT_CLEAR:
        chat_session.last_filters = None
        db_session.commit()
        bot_reply = "I've cleared our chat context. What kind of products are you looking for today?"
        
        bot_msg_rec = ChatMessage(session_id=chat_session.id, sender='bot', message=bot_reply)
        db_session.add(bot_msg_rec)
        db_session.commit()

        return jsonify({
            'message': bot_reply,
            'intent': INTENT_CLEAR,
            'session_token': session_token,
            'filters': {},
            'products': []
        }), 200

    if intent == INTENT_GREETING:
        bot_reply = "Hello! 👋 I am your AI Shopping Assistant. Tell me what you're looking for! For example:\n- *'I need a gaming laptop under ₹70,000'*\n- *'Show Samsung phones under 25k with good battery'*\n- *'Suggest running shoes below 3000'*"
        
        bot_msg_rec = ChatMessage(session_id=chat_session.id, sender='bot', message=bot_reply)
        db_session.add(bot_msg_rec)
        db_session.commit()

        return jsonify({
            'message': bot_reply,
            'intent': INTENT_GREETING,
            'session_token': session_token,
            'filters': {},
            'products': []
        }), 200

    # Parse parameters with contextual memory
    parsed_filters = parse_query(user_message, previous_filters=previous_filters)
    
    # Save updated filters back to session
    chat_session.last_filters = json.dumps(parsed_filters)
    db_session.commit()

    all_products = db_session.query(Product).all()

    # Handle COMPARE Intent
    if intent == INTENT_COMPARE:
        # Determine which products to compare from context or fresh search
        candidate_result = rank_products_for_query(all_products, parsed_filters)
        target_prods = candidate_result['products']

        if len(target_prods) >= 2:
            comp_data = compare_products(target_prods[:3])
            bot_reply = f"Here is the side-by-side comparison for the top matches:\n\n{comp_data['recommendation']}"
            
            bot_msg_rec = ChatMessage(
                session_id=chat_session.id,
                sender='bot',
                message=bot_reply,
                extracted_filters=json.dumps(parsed_filters),
                recommended_products=json.dumps([p['id'] for p in target_prods[:3]])
            )
            db_session.add(bot_msg_rec)
            db_session.commit()

            return jsonify({
                'message': bot_reply,
                'intent': INTENT_COMPARE,
                'session_token': session_token,
                'filters': parsed_filters,
                'products': target_prods[:3],
                'comparison': comp_data
            }), 200

    # Standard Search & Recommendation
    ranking_result = rank_products_for_query(all_products, parsed_filters)
    recommended_prods = ranking_result['products']
    is_relaxed = ranking_result['is_relaxed']
    relaxation_msg = ranking_result['relaxation_message']

    # Log search analytics
    log_search_query(
        user_id=user_id,
        query=user_message,
        extracted_category=parsed_filters.get('category'),
        budget=parsed_filters.get('max_price'),
        intent=intent,
        result_count=len(recommended_prods)
    )

    if not recommended_prods:
        bot_reply = "I couldn't find any products in our catalog matching those criteria even after relaxing search constraints. Try asking for a broader category or higher budget!"
    elif is_relaxed and relaxation_msg:
        bot_reply = relaxation_msg
    else:
        top_prod = recommended_prods[0]
        bot_reply = f"Here are the top matches for your request! {top_prod.get('ai_explanation', '')}"

    bot_msg_rec = ChatMessage(
        session_id=chat_session.id,
        sender='bot',
        message=bot_reply,
        extracted_filters=json.dumps(parsed_filters),
        recommended_products=json.dumps([p['id'] for p in recommended_prods])
    )
    db_session.add(bot_msg_rec)
    db_session.commit()

    return jsonify({
        'message': bot_reply,
        'intent': intent,
        'session_token': session_token,
        'filters': parsed_filters,
        'products': recommended_prods,
        'is_relaxed': is_relaxed,
        'relaxation_message': relaxation_msg
    }), 200

@chat_bp.route('/chat/history', methods=['GET'])
def get_chat_history():
    session_token = request.args.get('session_token')
    if not session_token:
        return jsonify([]), 200

    chat_session = db_session.query(ChatSession).filter(ChatSession.session_token == session_token).first()
    if not chat_session:
        return jsonify([]), 200

    messages = db_session.query(ChatMessage).filter(ChatMessage.session_id == chat_session.id).order_by(ChatMessage.created_at.asc()).all()
    return jsonify([m.to_dict() for m in messages]), 200
