import json
from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.db import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(120), unique=True, nullable=False)
    password = Column(String(255), nullable=False)
    role = Column(String(20), default='CUSTOMER') # CUSTOMER or ADMIN
    created_at = Column(DateTime, default=datetime.utcnow)

    reviews = relationship('Review', back_populates='user', cascade='all, delete-orphan')
    orders = relationship('Order', back_populates='user', cascade='all, delete-orphan')
    cart_items = relationship('Cart', back_populates='user', cascade='all, delete-orphan')
    wishlist_items = relationship('Wishlist', back_populates='user', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'role': self.role,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Category(Base):
    __tablename__ = 'categories'

    id = Column(Integer, primary_key=True)
    name = Column(String(100), unique=True, nullable=False)

    products = relationship('Product', back_populates='category_obj')

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name
        }

class Product(Base):
    __tablename__ = 'products'

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    category = Column(String(100), nullable=False)
    category_id = Column(Integer, ForeignKey('categories.id'), nullable=True)
    brand = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)
    discount = Column(Float, default=0.0) # Percentage discount e.g. 10.0
    rating = Column(Float, default=4.0)
    stock = Column(Integer, default=50)
    image_url = Column(Text, nullable=True)
    specifications = Column(Text, nullable=True) # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)

    category_obj = relationship('Category', back_populates='products')
    reviews = relationship('Review', back_populates='product', cascade='all, delete-orphan')

    def get_specs_dict(self):
        if not self.specifications:
            return {}
        try:
            return json.loads(self.specifications)
        except Exception:
            return {}

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'category_id': self.category_id,
            'brand': self.brand,
            'price': self.price,
            'discount': self.discount,
            'discounted_price': round(self.price * (1 - self.discount / 100.0), 2) if self.discount else self.price,
            'rating': round(self.rating, 1),
            'stock': self.stock,
            'image_url': self.image_url,
            'specifications': self.get_specs_dict(),
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Review(Base):
    __tablename__ = 'reviews'

    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    rating = Column(Float, nullable=False)
    comment = Column(Text, nullable=False)
    sentiment = Column(String(20), default='Neutral') # Positive, Neutral, Negative
    created_at = Column(DateTime, default=datetime.utcnow)

    product = relationship('Product', back_populates='reviews')
    user = relationship('User', back_populates='reviews')

    def to_dict(self):
        return {
            'id': self.id,
            'product_id': self.product_id,
            'user_id': self.user_id,
            'user_name': self.user.name if self.user else 'Anonymous',
            'rating': self.rating,
            'comment': self.comment,
            'sentiment': self.sentiment,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class Cart(Base):
    __tablename__ = 'cart'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, default=1)

    user = relationship('User', back_populates='cart_items')
    product = relationship('Product')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'quantity': self.quantity,
            'product': self.product.to_dict() if self.product else None
        }

class Wishlist(Base):
    __tablename__ = 'wishlist'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)

    user = relationship('User', back_populates='wishlist_items')
    product = relationship('Product')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'product_id': self.product_id,
            'product': self.product.to_dict() if self.product else None
        }

class Order(Base):
    __tablename__ = 'orders'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    total_amount = Column(Float, nullable=False)
    status = Column(String(50), default='Pending') # Pending, Processing, Shipped, Delivered, Cancelled
    shipping_address = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship('User', back_populates='orders')
    items = relationship('OrderItem', back_populates='order', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'user_name': self.user.name if self.user else 'User',
            'user_email': self.user.email if self.user else '',
            'total_amount': self.total_amount,
            'status': self.status,
            'shipping_address': self.shipping_address,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'items': [item.to_dict() for item in self.items]
        }

class OrderItem(Base):
    __tablename__ = 'order_items'

    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, ForeignKey('orders.id'), nullable=False)
    product_id = Column(Integer, ForeignKey('products.id'), nullable=False)
    quantity = Column(Integer, nullable=False)
    price = Column(Float, nullable=False)

    order = relationship('Order', back_populates='items')
    product = relationship('Product')

    def to_dict(self):
        return {
            'id': self.id,
            'order_id': self.order_id,
            'product_id': self.product_id,
            'product_name': self.product.name if self.product else 'Product',
            'product_image': self.product.image_url if self.product else '',
            'quantity': self.quantity,
            'price': self.price
        }

class ChatSession(Base):
    __tablename__ = 'chat_sessions'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    session_token = Column(String(100), unique=True, nullable=False)
    last_filters = Column(Text, nullable=True) # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)

    messages = relationship('ChatMessage', back_populates='session', cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'session_token': self.session_token,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class ChatMessage(Base):
    __tablename__ = 'chat_messages'

    id = Column(Integer, primary_key=True)
    session_id = Column(Integer, ForeignKey('chat_sessions.id'), nullable=False)
    sender = Column(String(20), nullable=False) # user or bot
    message = Column(Text, nullable=False)
    extracted_filters = Column(Text, nullable=True) # JSON
    recommended_products = Column(Text, nullable=True) # JSON list of IDs or objects
    created_at = Column(DateTime, default=datetime.utcnow)

    session = relationship('ChatSession', back_populates='messages')

    def to_dict(self):
        filters_dict = None
        if self.extracted_filters:
            try:
                filters_dict = json.loads(self.extracted_filters)
            except Exception:
                pass
        
        products_list = None
        if self.recommended_products:
            try:
                products_list = json.loads(self.recommended_products)
            except Exception:
                pass

        return {
            'id': self.id,
            'session_id': self.session_id,
            'sender': self.sender,
            'message': self.message,
            'extracted_filters': filters_dict,
            'recommended_products': products_list,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }

class SearchAnalytics(Base):
    __tablename__ = 'search_analytics'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=True)
    query = Column(Text, nullable=False)
    extracted_category = Column(String(100), nullable=True)
    budget = Column(Float, nullable=True)
    intent = Column(String(50), nullable=True)
    result_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'query': self.query,
            'extracted_category': self.extracted_category,
            'budget': self.budget,
            'intent': self.intent,
            'result_count': self.result_count,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
