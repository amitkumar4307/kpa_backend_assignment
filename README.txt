# KPA Form API - Assignment (Amit Kumar)

# Tech Stack:
- Python 3.12.4
- Django 5.2
- Django REST Framework
- PostgreSQL
- Postman
- Docker (Optional)

# Features Implemented:
1. POST /api/forms/ → Add form data (with optional file)
2. GET /api/forms/ → List submitted forms

## 🛠️ Setup Instructions:

1. Clone this project or extract ZIP.
2. Create a virtual environment:
   python -m venv venv
   source venv/bin/activate  (or venv\Scripts\activate on Windows)
3. Install required packages:
   pip install -r requirements.txt
4. Add a `.env` file with:
   DB_NAME=kpa_db
   DB_USER=postgres
   DB_PASSWORD=123456789
   DB_HOST=127.0.0.1
   DB_PORT=5432
5. Apply migrations:
   python manage.py makemigrations
   python manage.py migrate
6. Run server:
   python manage.py runserver

 API Endpoints

| Method | Endpoint       | Description          |
|--------|----------------|----------------------|
| POST   | /api/forms/    | Submit form data     |
| GET    | /api/forms/    | Get list of forms    |

# Assumptions:
- Name, Phone, and Email are required
- File upload is optional (PDF, DOC, etc.)

# Status:
Successfully working and tested with Postman
