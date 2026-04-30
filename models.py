"""
Mandachan — Database Models
"""

from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Product(db.Model):
    """Keychain product."""
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    slug = db.Column(db.String(64), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    detail = db.Column(db.String(255), nullable=False)
    price = db.Column(db.Float, nullable=False)
    image = db.Column(db.String(255), nullable=False)
    badge = db.Column(db.String(32), nullable=True)        # e.g. "Best Seller", "New"
    badge_class = db.Column(db.String(32), nullable=True)   # CSS class, e.g. "new"
    in_stock = db.Column(db.Boolean, default=True)
    sort_order = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'slug': self.slug,
            'name': self.name,
            'detail': self.detail,
            'price': self.price,
            'priceFormatted': f'${self.price:.2f}',
            'image': self.image,
            'badge': self.badge,
            'badgeClass': self.badge_class,
            'inStock': self.in_stock,
        }


class Subscriber(db.Model):
    """Newsletter subscriber."""
    __tablename__ = 'subscribers'

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    subscribed_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'email': self.email,
            'subscribedAt': self.subscribed_at.isoformat() if self.subscribed_at else None,
        }


class Testimonial(db.Model):
    """Customer testimonial."""
    __tablename__ = 'testimonials'

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)
    author_name = db.Column(db.String(120), nullable=False)
    author_title = db.Column(db.String(120), nullable=False)
    author_initial = db.Column(db.String(2), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'text': self.text,
            'name': self.author_name,
            'title': self.author_title,
            'initial': self.author_initial,
        }


class ContactMessage(db.Model):
    """Contact form message."""
    __tablename__ = 'contact_messages'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    email = db.Column(db.String(255), nullable=False)
    message = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'message': self.message,
            'createdAt': self.created_at.isoformat() if self.created_at else None,
        }
