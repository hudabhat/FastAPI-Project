🚀 FastAPI Project – RESTful API with PostgreSQL

About the Project

This project is a Social Media Post Management API built using FastAPI, designed to simulate core backend functionality of a social media platform.

The API allows users to create, read, update, and delete social media posts, demonstrating how real-world applications handle data flow between clients and databases. All data is stored in a PostgreSQL database, integrated using the psycopg2 module.

✨ Features

1. High-performance API powered by FastAPI

2. PostgreSQL database integration using psycopg2

3. Full CRUD operations

4. API testing using Postman

5. Interactive API docs with Swagger UI

6. Clean and modular project structure

7. Environment-based configuration support

| Technology     | Purpose                     |
| -------------- | --------------------------- |
| **FastAPI**    | API framework               |
| **Python**     | Backend language            |
| **PostgreSQL** | Relational database         |
| **psycopg2**   | PostgreSQL database adapter |
| **Postman**    | API testing                 |
| **Uvicorn**    | ASGI server                 |

fastapi-project/
│
├── main.py
├── database.py
├── models.py
├── routes/
│   └── api.py
├── requirements.txt
├── .gitignore
└── README.md

API Endpoints (HTTP Requests):
1. GET – Retrieve post
GET /items - fetches records from database.
2. POST – Create new post
POST /items
Request Body (JSON):
{
  "name": "post Name",
  "description": "post Description"
}
Adds a new record to PostgreSQL.
3. PUT – Update existing post
PUT /items/{id} - Updates an existing post using its ID.
4. DELETE – Remove post
DELETE /items/{id} - Deletes a post from the database.

API Testing with Postman

1. All endpoints were thoroughly tested using Postman, ensuring:
2. Correct HTTP status codes
3. Proper request/response handling
4. Reliable database transactions
5. Postman was used to test GET, POST, PUT, and DELETE requests.

Database Integration (PostgreSQL)

1. Connected using psycopg2
2. Secure connection handling
3. SQL queries executed for CRUD operations
4. Designed to handle real-world relational data

API Documentation
Once running, access:

Swagger UI:
👉 http://127.0.0.1:8000/docs

ReDoc:
👉 http://127.0.0.1:8000/redoc

Future Enhancements

🔐 Authentication & Authorization
🧪 Unit & integration testing
🐳 Docker support
🌐 Deployment to cloud (AWS / Render / Railway)





