# Mandachan Store

Aesthetic keychains e-commerce landing page built with **Flask** + vanilla HTML/CSS/JS.

## Features

- Impressionist art gallery aesthetic with soft pastel colors
- Product catalog loaded from SQLite database via REST API
- Newsletter subscription with email storage
- Contact form with message persistence
- Responsive mobile-first design
- Scroll-reveal animations (no frameworks)
- Admin API endpoints for viewing subscribers & messages

## Tech Stack

- **Backend:** Python / Flask / Flask-SQLAlchemy / SQLite
- **Frontend:** HTML5 / CSS3 / Vanilla JavaScript
- **Fonts:** Cormorant Garamond + Inter (Google Fonts)

## Getting Started

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py
```

The app will be available at `http://127.0.0.1:5000`.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/products` | List all products |
| GET | `/api/products/<id>` | Get product detail |
| GET | `/api/testimonials` | List testimonials |
| POST | `/api/subscribe` | Newsletter signup |
| POST | `/api/contact` | Send contact message |
| GET | `/api/admin/subscribers` | View subscribers |
| GET | `/api/admin/messages` | View messages |

## License

MIT
