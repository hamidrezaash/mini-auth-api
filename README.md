Mini Auth API 🔐

A simple authentication API built with Django and JWT.

Features
User Registration
User Login
JWT Token Authentication
Protected Profile Endpoint
SQLite Database
Project Structure
core/
accounts/
manage.py
requirements.txt
README.md
Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/mini-auth-api.git
cd mini-auth-api

Create and activate a virtual environment:

Windows
python -m venv venv
venv\Scripts\activate
Linux / Mac
python -m venv venv
source venv/bin/activate

Install dependencies:

pip install -r requirements.txt

Apply migrations:

python manage.py migrate

Run the server:

python manage.py runserver

Server will start at:

http://127.0.0.1:8000/
API Endpoints
1. Register User

POST

/register/

Request Body:

{
  "username": "ali",
  "password": "123456"
}

Success Response:

{
  "message": "user created successfully"
}

Validation:

Username must be unique
Password must contain at least 6 characters
2. Login User

POST

/login/

Request Body:

{
  "username": "ali",
  "password": "123456"
}

Success Response:

{
  "token": "JWT_TOKEN"
}
3. User Profile

GET

/profile/

Headers:

Authorization: Bearer JWT_TOKEN

Success Response:

{
  "username": "ali"
}

Possible Errors:

{
  "error": "token required"
}
{
  "error": "token expired"
}
{
  "error": "invalid token"
}
Technologies Used
Python
Django
PyJWT
SQLite
Requirements
Django==6.0.6
PyJWT==2.10.1
Postman Collection

The Postman collection is included in the repository:

MiniAuthAPI.postman_collection.json

Import it into Postman and test all endpoints.

Author

HamidReza Shiri