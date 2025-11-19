# 📝 Django Todo App

## 🚀 Quick Start Guide

### ✅ Check Python Version

```bash
python --version
```

### ✅ Check Pip Version

```bash
pip --version
```

### ✅ Create and Enable Virtual Environment

1. **Initialize virtual environment:**
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment:**
   ```bash
   .\venv\Scripts\activate.bat
   ```

### ✅ Install Django

```bash
pip install Django
```

### ✅ Create Django Project

```bash
django-admin startproject mysite .
```

### ✅ Create Todo App

```bash
python manage.py startapp todo
```

### ✅ Update Configuration Files

- Update `views.py` and `urls.py` in todo app to render UI
- Update todo urls in `mysite/urls.py`
- Update `todo/models.py` with the schemas
- Register TodoConfig in `mysite/settings.py`

### ✅ Initialize Database

```bash
python manage.py migrate
```

---

## 🔄 Database Migrations

### Create Migration for Todo App

```bash
python manage.py makemigrations todo
```

### View SQL Migration (Optional)

```bash
python manage.py sqlmigrate todo 0001
```

### Apply Migrations to Database

```bash
python manage.py migrate
```

---

## 👨‍💼 Django Admin Setup

### Create Superuser Account

```bash
python manage.py createsuperuser
```

> Enter username, email & password when prompted

### Register Todo App in Admin

Update `todo/admin.py` to make the todo app appear in Django admin

---

## 🌐 Start Development Server

```bash
python manage.py runserver
```

The app will be available at `http://127.0.0.1:8000/`

---

## 📡 API Details

| Method | Endpoint | Description |
|--------|----------|-------------|
| **GET** | `/` | Welcome message - Test if API is running |
| **GET** | `/health/` | Health status check - Returns `{"status": "OK"}` |
| **GET** | `/todos/` | Get all todos (limited to 10 most recent) |
| **GET** | `/todos/<author_id>/` | Get all todos by a specific author |
| **GET** | `/todo/<author_id>/<post_id>/` | Get a single todo by author and post ID |
| **POST** | `/author/create/` | Create a new author - Accepts JSON with `author_name` |
| **POST** | `/todo/create/` | Create a new todo - Accepts JSON with todo details |
| **PUT** | `/todo/update/<todo_id>/` | Update an existing todo |

### 🔍 API Endpoint Details

#### 1️⃣ **GET `/`** - Welcome Endpoint
- **Description:** Welcome message for the Todo API
- **Response:** Plain text welcome message
- **Status Code:** 200

#### 2️⃣ **GET `/health/`** - Health Status Check
- **Description:** Returns the current health status of the API
- **Response:** `{"status": "OK"}`
- **Status Code:** 200

#### 3️⃣ **GET `/todos/`** - Retrieve All Todos
- **Description:** Retrieves all todos from the database (limited to 10 most recent)
- **Method:** GET only
- **Response:** JSON array of todos with id, title, description, creation date, and author
- **Status Code:** 200 (success) | 405 (method not allowed)

#### 4️⃣ **GET `/todos/<author_id>/`** - Get Todos by Author
- **Description:** Retrieves all todos created by a specific author
- **Parameters:** 
  - `author_id` (int): The ID of the author
- **Method:** GET only
- **Response:** JSON array of todos for the specified author
- **Status Code:** 200 (success) | 405 (method not allowed)

#### 5️⃣ **GET `/todo/<author_id>/<post_id>/`** - Get Single Todo
- **Description:** Retrieves a specific todo by its ID and verifies it belongs to the specified author
- **Parameters:**
  - `author_id` (int): The ID of the author who owns the todo
  - `post_id` (int): The ID of the todo to retrieve
- **Method:** GET only
- **Response:** JSON object containing todo details (id, title, description, creation date)
- **Status Code:** 200 (success) | 404 (not found) | 405 (method not allowed)

#### 6️⃣ **POST `/author/create/`** - Create Author
- **Description:** Creates a new author with the provided author name
- **Method:** POST
- **Request Body:** JSON with `author_name` field
- **Response:** JSON object with created author's id and author_name
- **Status Code:** 201 (created)

#### 7️⃣ **POST `/todo/create/`** - Create Todo
- **Description:** Creates a new todo with title, description, and associated author
- **Method:** POST
- **Request Body:** JSON with todo details (title, description, author_id)
- **Response:** JSON object with created todo's details
- **Status Code:** 201 (created)

#### 8️⃣ **PUT `/todo/update/<todo_id>/`** - Update Todo
- **Description:** Updates an existing todo with new information
- **Parameters:**
  - `todo_id` (int): The ID of the todo to update
- **Method:** PUT
- **Request Body:** JSON with updated todo details
- **Response:** JSON object with updated todo's details
- **Status Code:** 200 (success) | 404 (not found)


