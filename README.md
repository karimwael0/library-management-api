# 📚 Library Management System API

A modern, full-featured backend system for managing a library, built with **FastAPI, SQLAlchemy, and SQLite**. Includes **real-time low-stock alerts**, **email notifications**, and a **dashboard** for monitoring.

## ✨ Features

- 📚 **Book & Member Management**  
  Add, view, update, and delete books and members.

- 🔁 **Issue & Return Books**  
  Track book circulation with stock management.

- ⚠️ **Low-Stock Alert System**  
  Automatically triggers alerts when book copies fall below threshold.

- 📨 **Email Notifications**  
  Sends real-time email alerts using SMTP (e.g., Gmail).

- 📊 **Admin Dashboard**  
  View recent alerts in a clean, responsive HTML dashboard.

- 📄 **Interactive API Docs**  
  Auto-generated Swagger UI at `/docs`.

- 💾 **Persistent Storage**  
  Uses SQLite for reliable data persistence.

---

## 🛠️ Tech Stack

- **Backend**: FastAPI (Python)
- **Database**: SQLite + SQLAlchemy ORM
- **Validation**: Pydantic
- **Frontend**: HTML, CSS, JavaScript (Bootstrap)
- **Alerting**: SMTP (Gmail), Logging
- **Hosting Ready**: Easily deployable on Render, Vercel, or AWS

---

## 🚀 Quick Start

### 1. Clone the repo

````bash
git clone https://github.com/karimwael0/library-management-api.git
cd library-management-api

python -m venv venv
venv\Scripts\activate  # Windows
# venv/bin/activate    # macOS/Linux

pip install -r requirements.txt

uvicorn main:app --reload

Open in browser
📄 API Docs: http://127.0.0.1:8000/docs
📊 Dashboard: http://127.0.0.1:8000/dashboard

## 🔐 Email Configuration (Optional)

To enable email alerts:

1. Create a `.env` file in the project root:
```env
EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
ALERT_RECIPIENT=admin@library.com
📌 How to get Gmail App Password
````
