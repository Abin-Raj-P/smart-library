# 📚 Smart Library Management System

A modern, feature-rich Library Management System built with **Django** and **PostgreSQL**, featuring innovative tools that go beyond basic book management.

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-5.x-green?style=flat-square&logo=django)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue?style=flat-square&logo=postgresql)
![Bootstrap](https://img.shields.io/badge/Bootstrap-5.3-purple?style=flat-square&logo=bootstrap)

---

## 🚀 Key Features

- **QR Code Checkout** — Scan to borrow and return books instantly without manual entry
- **Smart Recommendations** — Personalized book suggestions based on reading history
- **Real-time Seat Booking** — Reserve reading room seats with live availability
- **Auto Fine System** — Automatic overdue fine calculation with payment receipts
- **Analytics Dashboard** — Charts, reports and insights for admins
- **Digital Library** — PDF and eBook upload with inline browser reader
- **REST API** — Full Django REST Framework powered API
- **Role-based Access** — Member, Librarian and Admin roles with different UI
- **Email Notifications** — Auto reminders for due dates and overdue books

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Django 5.x, Python 3.12 |
| Database | PostgreSQL 16 |
| Frontend | HTML5, CSS3, Bootstrap 5, JavaScript |
| API | Django REST Framework |
| QR Code | qrcode Python library |
| Charts | Chart.js |
| Task Queue | Celery + Redis |

---

## 👥 User Roles

| Role | Access Level |
|------|-------------|
| **Member** | Browse books, borrow, pay fines, book seats, get recommendations |
| **Librarian** | Issue and return books, manage catalog, view all records, analytics |
| **Admin** | Full system access, manage users, delete books, configure settings |

---

## ⚙️ Local Setup

### Prerequisites
- Python 3.12+
- PostgreSQL 16
- Git

### Installation Steps

**1. Clone the repository**
```bash
git clone https://github.com/yourusername/smart-library.git
cd smart-library
```

**2. Create and activate virtual environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Setup environment variables**
```bash
cp .env.example .env
```
Edit `.env` with your database credentials:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
DB_NAME=library_db
DB_USER=postgres
DB_PASSWORD=your-postgres-password
DB_HOST=localhost
DB_PORT=5432
```

**5. Create PostgreSQL database**
```sql
CREATE DATABASE library_db;
```

**6. Run migrations**
```bash
python manage.py migrate
```

**7. Create superuser**
```bash
python manage.py createsuperuser
```

**8. Run the development server**
```bash
python manage.py runserver
```

**9. Open in browser**
```
http://127.0.0.1:8000
```

---

## 📁 Project Structure
```
smart-library/
├── core/                  # Django project settings and URLs
├── users/                 # Authentication, profiles, roles
├── catalog/               # Books, authors, categories, search
├── borrowing/             # Borrow records, QR code checkout
├── fines/                 # Fine management and payments
├── reservations/          # Seat and reading room booking
├── notifications/         # Email alerts and reminders
├── analytics/             # Dashboard, charts, reports
├── templates/             # All HTML templates
│   ├── base.html
│   ├── users/
│   ├── catalog/
│   ├── borrowing/
│   ├── fines/
│   ├── reservations/
│   └── analytics/
├── static/                # CSS, JavaScript, images
│   ├── css/
│   └── js/
├── media/                 # Uploaded files (book covers, PDFs)
├── .env.example           # Environment variables template
├── manage.py
└── requirements.txt
```

---

## 🔑 Default Test Accounts

After setup, create these accounts via Django admin:

| Username | Role | Access |
|----------|------|--------|
| admin | Admin | Full system access |
| librarian1 | Librarian | Staff access |
| testmember | Member | Standard member |

---

## 📱 Key URLs

| URL | Description |
|-----|-------------|
| `/` | Home page |
| `/admin/` | Django admin panel |
| `/users/login/` | Login page |
| `/users/dashboard/` | User dashboard |
| `/catalog/books/` | Browse all books |
| `/catalog/search/` | Search books |
| `/borrowing/` | Borrow records |
| `/borrowing/qr-scan/` | QR code scanner |
| `/fines/` | Fines management |
| `/reservations/` | Seat booking |
| `/analytics/dashboard/` | Analytics |

---

## 💡 Innovations for CV

This project demonstrates the following real-world skills:

- **Django ORM** — Complex relationships, custom queries, signals
- **Role-based access control** — Custom user model with permissions
- **QR Code integration** — Generate and scan QR codes for checkout
- **File handling** — PDF upload, storage and inline browser rendering
- **REST API design** — Serializers, viewsets, authentication
- **Database design** — 10+ models with proper relationships
- **Frontend integration** — Bootstrap, Chart.js, vanilla JavaScript
- **Security** — CSRF protection, login required, cache control

---

## 🤝 Contributing

Pull requests are welcome. For major changes please open an issue first.

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 👨‍💻 Developer

**Abin Raj P**

Built as a full-stack portfolio project to demonstrate Django development skills.

> ⭐ If you found this project helpful, please give it a star on GitHub!
