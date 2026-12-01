# School IT Support Ticketing API 🎫

A lightweight, bilingual RESTful API built with **FastAPI** and **PostgreSQL** to manage IT support tickets within a school environment.
<p align="center">
<img width="1891" height="915" alt="لقطة شاشة 2026-12-02 003924" src="https://github.com/user-attachments/assets/9a49b2d7-af99-45b4-a401-52bc42fb537f" />
</p>
## ✨ Features

- **Full CRUD Operations:** Create, read, update, and delete support tickets seamlessly.
- **Bilingual Support (i18n):** Automatic language detection (Arabic & English) via the `Accept-Language` HTTP header.
- **Data Validation & Type Safety:** Strict input validation and standardized ticket statuses (`PENDING`, `RESOLVED`) using **Pydantic** and `StrEnum`.
- **Interactive API Documentation:** Modern, clean API reference powered by **Scalar** (in addition to Swagger UI).
- **Database Integration:** Secure ORM queries using **SQLAlchemy** connected to **PostgreSQL**.

## 🛠️ Tech Stack

- **Framework:** FastAPI
- **Database:** PostgreSQL
- **ORM:** SQLAlchemy
- **Validation:** Pydantic
- **Documentation:** Scalar FastAPI

## 📂 Project Structure

```text
├── app/
│   ├── database.py      # Database connection & session management
│   ├── main.py          # API endpoints & dependencies
│   ├── messages.py      # Bilingual translation dictionary (AR/EN)
│   ├── models.py        # SQLAlchemy database models
│   └── schemas.py       # Pydantic schemas & Enums
├── .env.example         # Environment variables template
├── .gitignore           # Ignored files & directories
├── requirements.txt     # Project dependencies
└── README.md            # Project documentation
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com
cd school-support-tickets-api
```

### 2. Create and activate a virtual environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux / macOS
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Copy the example environment file and update it with your PostgreSQL credentials:
```bash
cp .env.example .env
```

### 5. Run the application
```bash
uvicorn app.main:app --reload
```

After starting the server locally (`uvicorn app.main:app --reload`), you can test and explore the endpoints in your browser at:

- **Scalar UI:** `/scalar` (e.g., `http://localhost:8000/scalar`)
- **Swagger UI:** `/docs` (e.g., `http://localhost:8000/docs`)


### Endpoints Overview

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Welcome message (supports `Accept-Language: ar` or `en`) |
| `GET` | `/tickets` | Retrieve all support tickets |
| `GET` | `/tickets/{ticket_id}` | Retrieve a specific ticket by ID |
| `POST` | `/tickets` | Submit a new support ticket |
| `PUT` | `/tickets/{ticket_id}` | Update the status of an existing ticket |
| `DELETE` | `/tickets/{ticket_id}` | Delete a ticket by ID |


## 💡 Learning Journey

This project marks my first practical step into backend development. Through building it, I practiced:
- Designing RESTful endpoints and handling HTTP status codes.
- Structuring a FastAPI project with modular separation (`models`, `schemas`, `database`).
- Implementing data validation with Pydantic and `StrEnum`.
- Connecting a Python backend to a PostgreSQL database using SQLAlchemy.
