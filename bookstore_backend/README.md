# 📚 Bookstore Backend — Django + DRF

A Django REST Framework backend for the React Bookstore frontend.  
**Stack:** Django 4.2 · DRF · SimpleJWT · SQLite (default) / PostgreSQL · CORS

---

## 🗂 Project Structure

```
bookstore_backend/
├── bookstore/          # Django project config
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── books/              # Books app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── orders/             # Orders app
│   ├── models.py
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── auth_app/           # Admin JWT auth
│   ├── views.py
│   └── urls.py
├── core/               # Dashboard stats
│   ├── views.py
│   └── urls.py
├── media/              # Uploaded cover images
├── manage.py
├── seed.py             # Sample data seeder
├── requirements.txt
└── .env.example
```

---

## ⚡ Quick Start (Step-by-Step)

### 1. Set up Python virtual environment

```bash
cd bookstore_backend
python -m venv venv

# Activate it:
# Windows:
venv\Scripts\activate
# Mac / Linux:
source venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment (optional)

```bash
cp .env.example .env
# Edit .env if you want to change admin credentials or use PostgreSQL
```

### 4. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Create a superuser (for Django admin panel)

```bash
python manage.py createsuperuser
# OR use the default: username=admin  password=admin123
# (auto-created on first admin login if it doesn't exist)
```

### 6. Seed sample books

```bash
python seed.py
```

### 7. Start the backend server

```bash
python manage.py runserver 5000
```

Backend is now running at **http://localhost:5000**

---

## 🔗 Connecting to the React Frontend

Your frontend's `src/utils/baseURL.js` already points to `http://localhost:5000` — no changes needed.

### Start both servers

**Terminal 1 — Backend:**
```bash
cd bookstore_backend
source venv/bin/activate     # or venv\Scripts\activate on Windows
python manage.py runserver 5000
```

**Terminal 2 — Frontend:**
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at **http://localhost:5173**, backend at **http://localhost:5000**.  
They are connected automatically via CORS.

---

## 🌐 API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| GET | `/api/books/` | Public | All books |
| GET | `/api/books/<id>/` | Public | Single book |
| POST | `/api/books/create-book/` | Admin JWT | Add book |
| PUT | `/api/books/edit/<id>/` | Admin JWT | Update book |
| DELETE | `/api/books/<id>/` | Admin JWT | Delete book |
| POST | `/api/orders/` | Public | Place order |
| GET | `/api/orders/email/<email>/` | Public | Orders by user email |
| GET | `/api/orders/all/` | Admin JWT | All orders |
| POST | `/api/auth/admin/` | — | Admin login → returns JWT |
| GET | `/api/admin/` | Admin JWT | Dashboard stats |

---

## 🛡 Authentication Flow

### User (Firebase)
- Users register/login via **Firebase** on the frontend.
- Firebase handles user tokens completely. The backend does **not** need to verify Firebase tokens for orders — orders are created with the user's email from the frontend.

### Admin (Custom JWT)
1. Admin visits `/admin` in the React app.
2. Enters username + password.
3. Frontend calls `POST /api/auth/admin/` → Django returns a JWT `token`.
4. React stores `token` in `localStorage`.
5. All subsequent admin API calls send `Authorization: Bearer <token>` header.

**Default admin credentials:**
```
Username: admin
Password: admin123
```
Change these in `.env` before deploying.

---

## 🗄 Switching to PostgreSQL

1. Make sure PostgreSQL is running and create a database:
```sql
CREATE DATABASE bookstore_db;
```

2. In `bookstore/settings.py`, comment out the SQLite block and uncomment the PostgreSQL block:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'bookstore_db',
        'USER': 'postgres',
        'PASSWORD': 'yourpassword',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

3. Re-run migrations:
```bash
python manage.py migrate
python seed.py
```

---

## 🖼 Book Cover Images

The frontend uses local images from `src/assets/books/`.  
The `coverImage` field in the database stores just the **filename** (e.g. `book-1.png`).

The frontend's `getImgUrl.js` utility maps filenames to the local asset paths:
```js
// frontend/src/utils/getImgUrl.js — already handles this
```

If you want to serve images from the backend instead, place image files in `media/covers/` and update `getImgUrl.js` to point to `http://localhost:5000/media/covers/<filename>`.

---

## 🧪 Testing the API

You can test endpoints with curl or Postman:

```bash
# Get all books
curl http://localhost:5000/api/books/

# Admin login
curl -X POST http://localhost:5000/api/auth/admin/ \
  -H "Content-Type: application/json" \
  -d '{"username": "admin", "password": "admin123"}'

# Add a book (use the token from above)
curl -X POST http://localhost:5000/api/books/create-book/ \
  -H "Authorization: Bearer <your_token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "New Book", "category": "fiction", "newPrice": 9.99}'

# Place an order
curl -X POST http://localhost:5000/api/orders/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "1234567890",
    "address": {"city": "Mumbai", "country": "India", "state": "MH", "zipcode": "400001"},
    "productIds": [1, 2],
    "totalPrice": 34.98
  }'
```

---

## 🚀 Production Checklist

- [ ] Set `DEBUG = False` in settings
- [ ] Change `SECRET_KEY` to a strong random value
- [ ] Set `ALLOWED_HOSTS` to your domain
- [ ] Use PostgreSQL instead of SQLite
- [ ] Change `ADMIN_USERNAME` and `ADMIN_PASSWORD`
- [ ] Set up `gunicorn` or `uvicorn` as the WSGI server
- [ ] Configure `CORS_ALLOWED_ORIGINS` with your production frontend URL
- [ ] Serve media files via nginx or S3

---

## 🛠 Django Admin Panel

Visit **http://localhost:5000/admin/** to manage books and orders via Django's built-in admin UI.

Login with your superuser credentials (same as the ones you set via `createsuperuser`).
