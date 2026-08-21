import jwt
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash, check_password_hash
from config import Config
from app.models import User
from app.db import db_session

def register_user(name, email, password, role='CUSTOMER'):
    email_clean = email.strip().lower()
    existing = db_session.query(User).filter(User.email == email_clean).first()
    if existing:
        return None, "Email address already registered."

    hashed_pw = generate_password_hash(password)
    user = User(
        name=name.strip(),
        email=email_clean,
        password=hashed_pw,
        role=role.upper()
    )
    db_session.add(user)
    db_session.commit()

    token = create_jwt_token(user)
    return {'user': user.to_dict(), 'token': token}, None

def authenticate_user(email, password):
    email_clean = email.strip().lower()
    user = db_session.query(User).filter(User.email == email_clean).first()
    if not user:
        return None, "Invalid email or password."

    if not check_password_hash(user.password, password):
        return None, "Invalid email or password."

    token = create_jwt_token(user)
    return {'user': user.to_dict(), 'token': token}, None

def create_jwt_token(user):
    payload = {
        'user_id': user.id,
        'email': user.email,
        'role': user.role,
        'exp': datetime.utcnow() + Config.JWT_EXPIRATION_DELTA
    }
    return jwt.encode(payload, Config.SECRET_KEY, algorithm='HS256')
