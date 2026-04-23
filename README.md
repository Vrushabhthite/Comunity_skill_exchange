# 🔄 Community Skill Exchange Platform

A full-featured Django web application that enables individuals to share and exchange skills
without any financial transactions — a zero-cost collaborative learning ecosystem.

---

## 🚀 Quick Start

### 1. Clone / Extract the project
```bash
cd skill_exchange
```

### 2. Create & activate a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install django pillow
# For MySQL support:
pip install mysqlclient
```

### 4. Database setup

**SQLite (default – zero config):**
Already configured in `settings.py`. Skip to step 5.

**MySQL (production):**
```sql
CREATE DATABASE skill_exchange_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'skill_user'@'localhost' IDENTIFIED BY 'your_password';
GRANT ALL PRIVILEGES ON skill_exchange_db.* TO 'skill_user'@'localhost';
FLUSH PRIVILEGES;
```
Then edit `skill_exchange/settings.py` — uncomment the MySQL `DATABASES` block and fill in your credentials.

### 5. Apply migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### 6. Create an admin superuser
```bash
python manage.py createsuperuser
```

### 7. Run the development server
```bash
python manage.py runserver
```
Open **http://127.0.0.1:8000** in your browser.

---

## 📁 Project Structure

```
skill_exchange/
├── skill_exchange/          # Project config
│   ├── settings.py          # All settings (DB, static, media, auth)
│   └── urls.py              # Root URL dispatcher
│
├── accounts/                # 🔐 User Registration & Authentication
│   ├── models.py            # CustomUser (extends AbstractUser)
│   ├── views.py             # register, login, logout
│   ├── forms.py             # RegisterForm, LoginForm
│   └── urls.py              # /register/ /login/ /logout/
│
├── profiles/                # 👤 Profile Management
│   ├── models.py            # Profile (OneToOne → User)
│   ├── views.py             # view, edit, other-user-profile
│   ├── forms.py             # ProfileForm
│   ├── signals.py           # Auto-create profile on user creation
│   └── urls.py              # /profile/ /profile/edit/ /profile/<username>/
│
├── skills/                  # 🔍 Skill Listing & Search
│   ├── models.py            # Skill (ForeignKey → User)
│   ├── views.py             # list, add, delete
│   ├── forms.py             # SkillForm
│   └── urls.py              # /skills/ /skills/add/ /skills/delete/<pk>/
│
├── matching/                # 🤝 Skill Matching & Requests
│   ├── models.py            # SkillRequest (pending/accepted/rejected/completed)
│   ├── views.py             # send, list, accept/reject
│   ├── forms.py             # SkillRequestForm
│   └── urls.py              # /match/request/<id>/ /match/requests/
│
├── communication/           # 💬 Messaging
│   ├── models.py            # Message (sender, receiver, timestamp)
│   ├── views.py             # inbox, conversation
│   ├── forms.py             # MessageForm
│   └── urls.py              # /messages/ /messages/<username>/
│
├── feedback/                # ⭐ Feedback & Ratings
│   ├── models.py            # Feedback (rating 1–5, comment)
│   ├── views.py             # submit, view all
│   ├── forms.py             # FeedbackForm
│   └── urls.py              # /feedback/<username>/
│
├── static/
│   ├── css/main.css         # Complete custom stylesheet
│   └── js/main.js           # Alert auto-dismiss, chat scroll, confirmations
│
├── templates/
│   ├── base.html            # Navbar + messages + layout
│   ├── accounts/            # login.html, register.html
│   ├── profiles/            # profile.html, edit_profile.html, user_profile.html
│   ├── skills/              # skill_list.html, add_skill.html
│   ├── matching/            # send_request.html, my_requests.html
│   ├── communication/       # inbox.html, conversation.html
│   └── feedback/            # submit_feedback.html, all_feedback.html
│
└── media/                   # User-uploaded profile images (auto-created)
```

---

## 🌐 URL Reference

| URL | View | Description |
|-----|------|-------------|
| `/register/` | accounts | Create new account |
| `/login/` | accounts | Sign in |
| `/logout/` | accounts | Sign out |
| `/profile/` | profiles | Own profile |
| `/profile/edit/` | profiles | Edit profile |
| `/profile/<username>/` | profiles | View any user |
| `/skills/` | skills | Browse & search all skills |
| `/skills/add/` | skills | Add a new skill |
| `/skills/delete/<pk>/` | skills | Delete own skill |
| `/match/request/<skill_id>/` | matching | Send exchange request |
| `/match/requests/` | matching | View sent/received requests |
| `/match/request/<pk>/<action>/` | matching | Accept/reject/complete |
| `/messages/` | communication | Inbox |
| `/messages/<username>/` | communication | Chat thread |
| `/feedback/<username>/` | feedback | Submit rating |
| `/feedback/<username>/all/` | feedback | View all ratings |
| `/admin/` | Django admin | Full admin panel |

---

## ⚙️ Switching to MySQL

In `skill_exchange/settings.py`, comment out the SQLite block and uncomment the MySQL block:

```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'skill_exchange_db',
        'USER': 'skill_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '3306',
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
            'charset': 'utf8mb4',
        },
    }
}
```

---

## 🔧 Integrating Your Existing Frontend UI

If you have existing HTML/CSS/JS files:

1. **CSS files** → copy to `static/css/`
2. **JS files** → copy to `static/js/`
3. **Images/assets** → copy to `static/images/`
4. **HTML files** → copy to `templates/<app>/`
5. Add `{% load static %}` at the top of every HTML template
6. Replace hardcoded asset paths:
   ```html
   <!-- Before -->
   <link rel="stylesheet" href="css/style.css">
   <!-- After -->
   <link rel="stylesheet" href="{% static 'css/style.css' %}">
   ```
7. Extend base template where appropriate:
   ```html
   {% extends 'base.html' %}
   {% block content %}
     <!-- your page content here -->
   {% endblock %}
   ```
8. Run `python manage.py collectstatic` before deploying to production.

---

## 🛡️ Key Design Decisions

- **Custom User Model** (`accounts.CustomUser`) — always extend AbstractUser early; changing later requires resetting migrations.
- **Auto Profile Creation** — `profiles/signals.py` fires `post_save` on the user model, so every new registration instantly gets a `Profile` record.
- **Modular Apps** — each feature is a self-contained Django app with its own `models / views / forms / urls`, making the codebase easy to maintain and extend.
- **MySQL-ready** — all models use `ForeignKey`/`OneToOne` with proper `on_delete` constraints; `unique_together` prevents duplicate requests/reviews.
