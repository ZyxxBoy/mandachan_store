"""
Mandachan — Database Seeder
Seeds initial products & testimonials if the tables are empty.
"""

from models import db, Product, Testimonial


def seed_data():
    """Populate database with initial data (only if empty)."""

    # --- Products ---
    if Product.query.count() == 0:
        products = [
            Product(
                slug='sakura', name='Sakura Dream',
                detail='Cherry blossom resin charm with gold leaf',
                price=18.00, image='images/keychain-sakura.png',
                badge='Best Seller', badge_class=None, sort_order=1
            ),
            Product(
                slug='luna', name='Luna Crescent',
                detail='Translucent moon with starry glitter',
                price=22.00, image='images/keychain-moon.png',
                badge='New', badge_class='new', sort_order=2
            ),
            Product(
                slug='neko', name='Neko Blossom',
                detail='Cat charm with dried flowers in resin',
                price=20.00, image='images/keychain-cat.png',
                badge=None, badge_class=None, sort_order=3
            ),
            Product(
                slug='butterfly', name='Papillon',
                detail='Iridescent butterfly in lavender & mint',
                price=19.00, image='images/keychain-butterfly.png',
                badge=None, badge_class=None, sort_order=4
            ),
            Product(
                slug='oceana', name='Oceana',
                detail='Tiny ocean wave bottle with seashells',
                price=24.00, image='images/keychain-ocean.png',
                badge='New', badge_class='new', sort_order=5
            ),
            Product(
                slug='amethyst', name='Amethyst Glow',
                detail='Faceted crystal in purple & rose quartz',
                price=21.00, image='images/keychain-crystal.png',
                badge=None, badge_class=None, sort_order=6
            ),
        ]
        db.session.add_all(products)
        db.session.commit()
        print('[OK] Seeded 6 products.')

    # --- Testimonials ---
    if Testimonial.query.count() == 0:
        testimonials = [
            Testimonial(
                text='"The Sakura Dream keychain is absolutely stunning! The dried flowers inside look magical. I get compliments every single day."',
                author_name='Alyssa M.', author_title='Verified Buyer', author_initial='A'
            ),
            Testimonial(
                text='"I bought the Luna Crescent for my best friend and she cried happy tears. The craftsmanship is incredible for the price!"',
                author_name='Rachel K.', author_title='Verified Buyer', author_initial='R'
            ),
            Testimonial(
                text='"I\'ve been collecting Mandachan keychains for months. Each one feels like a tiny piece of art. The packaging is beautiful too!"',
                author_name='Sophie T.', author_title='Repeat Customer', author_initial='S'
            ),
        ]
        db.session.add_all(testimonials)
        db.session.commit()
        print('[OK] Seeded 3 testimonials.')
