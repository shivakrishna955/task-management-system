# Smart Task Management System

A Flask-based Task Management Web Application with Authentication, REST APIs, PostgreSQL integration, Pandas analytics, and WebSocket real-time updates.

---

## Features

- User Registration & Login
- Task CRUD Operations
- REST APIs
- PostgreSQL Database Integration
- Pandas & NumPy Analytics
- Real-Time Notifications using WebSockets
- Responsive Dashboard UI

---

## Technologies Used

- Python
- Flask
- PostgreSQL
- Flask-SQLAlchemy
- Flask-Login
- Flask-SocketIO
- Pandas
- NumPy
- HTML/CSS
- Bootstrap 5

---

## Project Structure

```bash
smart-task-manager/
│
├── app/
│   ├── models/
│   ├── routes/
│   ├── services/
│   ├── templates/
│   ├── static/
│   ├── config.py
│   ├── extensions.py
│   └── socket_events.py
│
├── requirements.txt
├── run.py
├── schema.sql
└── README.md
```

---

## Setup Instructions

### 1. Clone Repository

```bash
git clone <repository-url>
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Environment

#### Windows

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create `.env` file:

```env
SECRET_KEY=supersecretkey
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/taskdb
```

### 6. Run Application

```bash
python run.py
```

---

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tasks | Get all tasks |
| POST | /api/tasks | Create task |
| PUT | /api/tasks/<id> | Update task |
| DELETE | /api/tasks/<id> | Delete task |

---

## Analytics Features

- Total Tasks
- Completed Tasks
- Pending Tasks
- Completion Percentage

Using:
- Pandas DataFrame
- NumPy calculations

---

## WebSocket Features

- Real-time task notifications
- Live dashboard updates

---

## Author

Shiva Krishna