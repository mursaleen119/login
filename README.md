# Django User Management API

A comprehensive Django REST API project featuring user authentication, profile management, and admin capabilities with integrated Swagger documentation and Django Silk profiling.

## 📋 Table of Contents

- [Features](#features)
- [Technologies Used](#technologies-used)
- [Installation](#installation)
- [Running the Server](#running-the-server)
- [API Documentation](#api-documentation)
- [Authentication](#authentication)
- [API Endpoints](#api-endpoints)
- [Django Silk Profiling](#django-silk-profiling)
- [Project Structure](#project-structure)
- [Testing](#testing)
- [Contributing](#contributing)

---

## ✨ Features

### User APIs
- ✅ User Registration
- ✅ User Login with Token Authentication
- ✅ View Own Profile
- ✅ Change Password
- ✅ Reset Forgotten Password
- ✅ Token-based Authentication

### Admin APIs
- ✅ List All Users
- ✅ View User Details
- ✅ Activate/Deactivate Users
- ✅ Delete Users
- ✅ Reset User Passwords
- ✅ Admin-only Access Control

### Additional Features
- ✅ Swagger/OpenAPI Documentation
- ✅ Django Silk Performance Profiling
- ✅ CORS Support
- ✅ SQLite Database
- ✅ Token Authentication
- ✅ Clear API Separation (User vs Admin)

---

## 🛠 Technologies Used

- **Django 6.0** - Python Web Framework
- **Django REST Framework 3.16.1** - RESTful API Framework
- **drf-yasg 1.21.11** - Swagger/OpenAPI Documentation
- **Django CORS Headers 4.9.0** - CORS Support
- **Django Silk 5.4.3** - Performance Profiling
- **SQLite** - Database
- **Token Authentication** - Security

---

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd django-prac/school
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv env
   .\env\Scripts\activate

   # Linux/Mac
   python3 -m venv env
   source env/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install django==6.0
   pip install djangorestframework==3.16.1
   pip install django-cors-headers==4.9.0
   pip install drf-yasg==1.21.11
   pip install django-silk==5.4.3
   ```

4. **Apply database migrations**
   ```bash
   python manage.py migrate
   ```

5. **Create superuser (Admin)**
   ```bash
   python manage.py createsuperuser
   ```

---

## 🚀 Running the Server

### Development Server
```bash
python manage.py runserver
```

The server will start at: `http://127.0.0.1:8000/`

### Access Points
- **Swagger UI**: http://127.0.0.1:8000/
- **Swagger UI Alt**: http://127.0.0.1:8000/swagger/
- **Django Admin**: http://127.0.0.1:8000/admin/
- **Django Silk**: http://127.0.0.1:8000/silk/

---

## 📚 API Documentation

### Swagger Documentation
Access the interactive API documentation at:
- **URL**: http://127.0.0.1:8000/swagger/
- **Features**: 
  - Test APIs directly from browser
  - View request/response schemas
  - Authenticate with tokens
  - Detailed operation descriptions

### API Separation Guide
Refer to `API_SEPARATION_GUIDE.md` for detailed information about:
- User API endpoints and usage
- Admin API endpoints and permissions
- Security considerations
- Testing examples

---

## 🔐 Authentication

This API uses **Token Authentication**.

### Getting Your Token

1. **Register a new user**
   ```bash
   POST /api/user/register/
   Body: {
     "first_name": "John",
     "last_name": "Doe",
     "email": "john@example.com",
     "password": "securepass123"
   }
   ```
   Response includes your token.

2. **Login with existing credentials**
   ```bash
   POST /api/user/login/
   Body: {
     "email": "john@example.com",
     "password": "securepass123"
   }
   ```

### Using Your Token

Include the token in the `Authorization` header:
```
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

**In Swagger UI:**
1. Click the "Authorize" button (🔓 icon)
2. Enter: `Token <your_token>`
3. Click "Authorize"

---

## 🌐 API Endpoints

### User APIs (`/api/user/`)

#### Public Endpoints (No Authentication)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/user/register/` | Register new user |
| POST | `/api/user/login/` | Login and get token |
| POST | `/api/user/reset-password/` | Reset forgotten password |

#### Protected Endpoints (Requires Token)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/user/profile/` | Get own profile |
| POST | `/api/user/change-password/` | Change own password |

---

### Admin APIs (`/api/admin/`)

**All admin endpoints require administrator privileges (is_staff=True or is_superuser=True)**

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/admin/users/` | List all users |
| GET | `/api/admin/users/<id>/` | View specific user details |
| DELETE | `/api/admin/users/<id>/delete/` | Delete user permanently |
| POST | `/api/admin/users/<id>/activate/` | Activate user account |
| POST | `/api/admin/users/<id>/deactivate/` | Deactivate user account |
| POST | `/api/admin/users/<id>/reset-password/` | Admin reset user password |

---

## 📊 Django Silk Profiling

Django Silk provides request/response profiling and SQL query analysis.

### Accessing Silk
- **URL**: http://127.0.0.1:8000/silk/

### Features
- View all HTTP requests
- SQL query analysis
- Execution time tracking
- Memory usage monitoring
- Request/response inspection

### Usage
1. Navigate to http://127.0.0.1:8000/silk/
2. Make API requests through your application
3. View profiling data in Silk dashboard

---

## 📁 Project Structure

```
school/
├── manage.py                      # Django management script
├── db.sqlite3                     # SQLite database
├── README.md                      # This file
├── API_SEPARATION_GUIDE.md       # Detailed API documentation
│
├── school/                        # Project settings
│   ├── __init__.py
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL configuration
│   ├── wsgi.py
│   └── asgi.py
│
├── student/                       # Main app
│   ├── __init__.py
│   ├── models.py                 # Database models
│   ├── serializers.py            # DRF serializers
│   ├── views.py                  # API views
│   ├── urls.py                   # User API routes
│   ├── admin_urls.py             # Admin API routes
│   ├── admin.py                  # Django admin config
│   ├── apps.py
│   └── migrations/               # Database migrations
│
└── templates/                     # HTML templates
    ├── index.html                # Homepage
    └── registration/
        └── login.html            # Login page
```

---

## 🧪 Testing

### Using Swagger UI

1. Open http://127.0.0.1:8000/swagger/
2. Expand any endpoint
3. Click "Try it out"
4. Fill in required parameters
5. Click "Execute"

### Using cURL

#### Register User
```bash
curl -X POST http://127.0.0.1:8000/api/user/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "first_name": "John",
    "last_name": "Doe",
    "email": "john@example.com",
    "password": "pass123"
  }'
```

#### Login
```bash
curl -X POST http://127.0.0.1:8000/api/user/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "pass123"
  }'
```

#### Get Profile (with token)
```bash
curl -X GET http://127.0.0.1:8000/api/user/profile/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### Using Postman

1. Import endpoints from Swagger JSON: http://127.0.0.1:8000/swagger.json
2. Set Authorization header: `Token <your_token>`
3. Test all endpoints

---

## 🔧 Configuration

### CORS Settings
Current: `CORS_ALLOW_ALL_ORIGINS = True` (Development only)

For production, update in `settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "https://yourdomain.com",
    "https://www.yourdomain.com",
]
```

### Database
Default: SQLite (`db.sqlite3`)

For PostgreSQL/MySQL, update `DATABASES` in `settings.py`.

### Permissions
Current: Many endpoints use `AllowAny` for testing.

For production, update:
- User endpoints: `IsAuthenticated`
- Admin endpoints: `IsAdminUser`

---

## 📝 Models

### Student Model
```python
class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
```

### Article Model
```python
class article(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    published_date = models.DateTimeField(auto_now_add=True)
```

---

## 🔑 Key Features Explained

### Token Generation
- Automatically created on user registration
- Generated on login
- Stored in database
- Never expires (can be configured)

### User Registration
- Email used as username
- Password hashing with Django auth
- Automatic token generation
- Returns user details + token

### Admin Functions
- Separate URL routing (`/api/admin/`)
- Permission-based access control
- Full user management capabilities
- Password reset without old password

---

## 🚨 Security Notes

### Development Mode
- Debug mode is ON
- SECRET_KEY is exposed
- All CORS origins allowed
- Permissions set to AllowAny

### Production Checklist
- [ ] Set `DEBUG = False`
- [ ] Change `SECRET_KEY`
- [ ] Configure proper CORS origins
- [ ] Update permission classes
- [ ] Use environment variables
- [ ] Configure HTTPS
- [ ] Set up proper database
- [ ] Enable CSRF protection

---

## 📖 Additional Resources

- [Django Documentation](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [drf-yasg Documentation](https://drf-yasg.readthedocs.io/)
- [Django Silk Documentation](https://github.com/jazzband/django-silk)

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is for educational purposes.

---

## 👤 Author

Created as part of Django REST API learning project.

---

## 📞 Support

For issues or questions, please refer to:
- API Separation Guide: `API_SEPARATION_GUIDE.md`
- Swagger Documentation: http://127.0.0.1:8000/swagger/

---

## 🎉 Quick Start Commands

```bash
# Setup
python -m venv env
.\env\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser

# Run
python manage.py runserver

# Access
# Swagger: http://127.0.0.1:8000/
# Silk: http://127.0.0.1:8000/silk/
# Admin: http://127.0.0.1:8000/admin/
```

---

**Last Updated**: December 17, 2025
