"""
Mandachan — Flask Backend
Aesthetic keychains e-commerce landing page.
"""

from flask import Flask, render_template, jsonify, request
from models import db, Product, Subscriber, Testimonial, ContactMessage
from seed import seed_data

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///mandachan.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'mandachan-secret-key-2026'

db.init_app(app)

# ---------------------------------------------------------------------------
# Initialize DB & seed on first run
# ---------------------------------------------------------------------------
with app.app_context():
    db.create_all()
    seed_data()


# ===========================================================================
#  PAGE ROUTES
# ===========================================================================

@app.route('/')
def index():
    """Serve the main landing page."""
    return render_template('index.html')


# ===========================================================================
#  API — Products
# ===========================================================================

@app.route('/api/products')
def api_products():
    """Return all products as JSON."""
    products = Product.query.order_by(Product.sort_order).all()
    return jsonify([p.to_dict() for p in products])


@app.route('/api/products/<int:product_id>')
def api_product_detail(product_id):
    """Return a single product by ID."""
    product = Product.query.get_or_404(product_id)
    return jsonify(product.to_dict())


# ===========================================================================
#  API — Newsletter Subscribers
# ===========================================================================

@app.route('/api/subscribe', methods=['POST'])
def api_subscribe():
    """Subscribe an email to the newsletter."""
    data = request.get_json(silent=True) or {}
    email = data.get('email', '').strip().lower()

    if not email or '@' not in email:
        return jsonify({'success': False, 'message': 'Email tidak valid.'}), 400

    existing = Subscriber.query.filter_by(email=email).first()
    if existing:
        return jsonify({'success': True, 'message': 'Email sudah terdaftar sebelumnya!'})

    subscriber = Subscriber(email=email)
    db.session.add(subscriber)
    db.session.commit()

    return jsonify({'success': True, 'message': 'Berhasil berlangganan! ✨'}), 201


# ===========================================================================
#  API — Testimonials
# ===========================================================================

@app.route('/api/testimonials')
def api_testimonials():
    """Return all testimonials as JSON."""
    testimonials = Testimonial.query.order_by(Testimonial.id).all()
    return jsonify([t.to_dict() for t in testimonials])


# ===========================================================================
#  API — Contact Messages
# ===========================================================================

@app.route('/api/contact', methods=['POST'])
def api_contact():
    """Receive a contact message."""
    data = request.get_json(silent=True) or {}
    name = data.get('name', '').strip()
    email = data.get('email', '').strip().lower()
    message = data.get('message', '').strip()

    if not name or not email or not message:
        return jsonify({'success': False, 'message': 'Semua field harus diisi.'}), 400

    msg = ContactMessage(name=name, email=email, message=message)
    db.session.add(msg)
    db.session.commit()

    return jsonify({'success': True, 'message': 'Pesan berhasil dikirim! 💌'}), 201


# ===========================================================================
#  API — Admin: List Subscribers (simple)
# ===========================================================================

@app.route('/api/admin/subscribers')
def api_admin_subscribers():
    """List all newsletter subscribers (simple admin view)."""
    subs = Subscriber.query.order_by(Subscriber.subscribed_at.desc()).all()
    return jsonify([s.to_dict() for s in subs])


@app.route('/api/admin/messages')
def api_admin_messages():
    """List all contact messages (simple admin view)."""
    msgs = ContactMessage.query.order_by(ContactMessage.created_at.desc()).all()
    return jsonify([m.to_dict() for m in msgs])


# ===========================================================================
#  Run
# ===========================================================================

if __name__ == '__main__':
    app.run(debug=True, port=5000)
