# 🎓 Student Management System (Full Stack)

## 📖 Project Overview

The Student Management System is a full-stack web application built using **FastAPI** for the backend and **HTML, CSS, and JavaScript** for the frontend. The application allows authenticated users to securely manage student records through Create, Read, Update, and Delete (CRUD) operations.

This project was developed as part of a Full Stack Development Internship.

---

# ✨ Features

- 🔐 User Signup and Login
- 🔑 JWT Authentication
- 🛡️ Protected API Endpoints
- ➕ Add Student
- 📋 View Students
- ✏️ Update Student Details
- ❌ Delete Student
- 💾 SQLite Database Integration
- 📑 Interactive Swagger API Documentation
- 🐳 Docker Support

---

# 🛠️ Tech Stack

### Backend
- Python
- FastAPI
- SQLAlchemy
- SQLite
- JWT Authentication
- Uvicorn

### Frontend
- HTML5
- CSS3
- JavaScript

### Tools
- Git
- GitHub
- Docker
- Docker Compose
- VS Code

---

# 📁 Project Structure

```text
Student-Management-System-FullStack/
│
├── Backend/
│   ├── main.py
│   ├── auth.py
│   ├── crud.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── requirements.txt
│
├── Frontend/
│   ├── index.html
│   ├── style.css
│   ├── script.js
│
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

# 🚀 Running the Project (Without Docker)

## 1. Clone the Repository

```bash
git clone https://github.com/gurrapusalavishnu-create/Student-Management-System-FullStack.git
```

---

## 2. Go to the Backend Folder

```bash
cd Student-Management-System-FullStack/Backend
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Start the Backend Server

```bash
uvicorn main:app --reload
```

Backend URL:

```
http://127.0.0.1:8000
```

Swagger Documentation:

```
http://127.0.0.1:8000/docs
```

---

## 5. Run the Frontend

Open the **Frontend** folder in VS Code and launch **index.html** using the **Live Server** extension.

---

# 🐳 Running with Docker

Build and start the application:

```bash
docker compose up --build
```

If Docker Compose is not available, you can build and run manually:

```bash
docker build -t student-management-api .
```

```bash
docker run -p 8000:8000 student-management-api
```

---

# 📚 API Endpoints

## Authentication

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /signup | Register a new user |
| POST | /login | Login and receive JWT token |

## Student Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /students | Get all students |
| GET | /students/{id} | Get a student by ID |
| POST | /students | Create a new student |
| PUT | /students/{id} | Update student details |
| DELETE | /students/{id} | Delete a student |

---

# ✅ Testing

The application was tested using:

- Swagger UI
- Frontend User Interface
- CRUD Operations
- JWT Authentication

---

# 🔮 Future Enhancements

- Search functionality
- Pagination
- MySQL/PostgreSQL support
- Role-Based Access Control
- Responsive UI improvements

---

# 👨‍💻 Author

**Vishnu Gurrapusala**

GitHub: https://github.com/gurrapusalavishnu-create