# Matrimony Backend API (Tornado)

## Project Description
This is a backend API for a Matrimony platform built using Python Tornado. It allows users to register, login, create profiles, and search profiles.

---

## Setup Instructions

1. Install dependencies:
pip install -r requirements.txt

2. Run server:
python app.py

Server will run on:
http://localhost:8888

---

## Authentication

Login API returns a token.  
Use this token in headers:

Authorization: <your_token>

---

## API Endpoints

### 1. Register
POST /register

### 2. Login
POST /login

### 3. Create Profile
POST /profile

### 4. Get Profiles
GET /profile

### 5. Update Profile
PUT /profile

### 6. Delete Profile
DELETE /profile

### 7. Search Profiles
GET /search?city=Pune&age_min=20&age_max=30

---

## Features

- User authentication (JWT)
- Profile CRUD operations
- Search with filters (age, city, religion)
- Secure password handling

---

## Tech Stack

- Python
- Tornado
- SQLite
- SQLAlchemy