# Task Management API

A backend service for managing tasks, built with **Python**, **FastAPI**, **MongoDB**, and **Redis**.  
It provides a clean RESTful API for creating, updating, and tracking tasks with support for caching and dependency injection.  

---

## 🚀 Technologies Used

- **Python** – Core programming language.  
- **FastAPI** – High-performance web framework for building APIs.  
- **MongoDB** – NoSQL database for persistent storage of tasks and users.  
- **Redis** – In-memory data store used for caching and fast lookups.  

---

## 📖 API Overview

The API provides endpoints for managing users and tasks.  
Main features include:  

### Users
- **POST** `/users/register` – Register a new user.  
- **POST** `/users/login` – Authenticate a user and return a token.  
- **GET** `/users/me` – Get details of the authenticated user.  

### Tasks
- **POST** `/tasks` – Create a new task.  
- **GET** `/tasks` – List all tasks for the authenticated user.  
- **GET** `/tasks/{id}` – Retrieve details of a specific task.  
- **PUT** `/tasks/{id}` – Update an existing task.  
- **DELETE** `/tasks/{id}` – Delete a task.  

> ⚡ Responses are JSON formatted and use standard HTTP status codes.  
> Redis may be used for task caching to improve response times.  

---

## 🛠️ Running the Application

### Prerequisites
- Python 3.10+  
- MongoDB running locally or in the cloud  
- Redis running locally or in the cloud  

### Installation & Setup
1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/fastapi-tasks-management.git
   cd fastapi-tasks-management
   ```

2. **Create and activate a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate   # Linux/Mac
   venv\Scripts\activate      # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set environment variables** (example `.env` file)
   ```
   MONGO_URI=mongodb://localhost:27017/tasksdb
   REDIS_URL=redis://localhost:6379
   SECRET_KEY=your-secret-key
   ```

5. **Run the server**
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the API docs**  
   Open [http://localhost:8000/docs](http://localhost:8000/docs) for the interactive Swagger UI.  
