# Flask REST API - User Management

## Project Overview

This project is a REST API developed using Python and Flask. It performs CRUD (Create, Read, Update, Delete) operations on user data stored in memory.

---

## Features

- Get all users
- Get a user by ID
- Create a new user
- Update an existing user
- Delete a user
- JSON responses
- Input validation
- Email validation
- Proper HTTP status codes
- Modular project structure

---

## Technologies Used

- Python 3
- Flask
- Postman

---

## Project Structure

```
Flask-REST-API/
│
├── app.py
├── routes.py
├── data.py
├── models.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
```

---

## Installation

1. Clone the repository

```
git clone <repository-url>
```

2. Navigate into the project

```
cd Flask-REST-API
```

3. Create a virtual environment

```
python -m venv venv
```

4. Activate the virtual environment

Windows

```
venv\Scripts\activate
```

5. Install dependencies

```
pip install -r requirements.txt
```

6. Run the application

```
python app.py
```

---

## API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | /users | Get all users |
| GET | /users/<id> | Get user by ID |
| POST | /users | Create user |
| PUT | /users/<id> | Update user |
| DELETE | /users/<id> | Delete user |

---

## Sample POST Request

```json
{
    "name": "Anushree",
    "email": "anushree@gmail.com",
    "age": 22,
    "city": "Bengaluru"
}
```

---

## HTTP Status Codes

- 200 OK
- 201 Created
- 400 Bad Request
- 404 Not Found

---

## Testing

The API was tested using Postman.

---

## Author

Anushree M