# Jawad Store

A simple e-commerce web app built with Django and Bootstrap. Customers can browse products, add them to a cart and place cash-on-delivery orders.

## Features
- Product listing and search
- Shopping cart
- Sign up, login and logout
- Cash-on-delivery checkout
- Admin panel to manage products and view orders
- Responsive layout with a custom design

## Tech stack
Python, Django, Bootstrap 5, CSS, SQLite (local), PostgreSQL (production)

## Run locally (Windows)
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
    python manage.py migrate
    python manage.py seed
    python manage.py createsuperuser
    python manage.py runserver

Store: http://127.0.0.1:8000 | Admin: http://127.0.0.1:8000/admin

## Deploy on Render
- Create a PostgreSQL database and a Web Service
- Build command: `bash build.sh`
- Start command: `gunicorn config.wsgi`
- Environment variables: `DATABASE_URL`, `SECRET_KEY`, `ADMIN_USER`, `ADMIN_PASSWORD`, `PYTHON_VERSION=3.12.8`

## Pricing
| Package | Price (PKR) |
|---|---|
| Basic store setup (this version, your name and products) | 25,000 |
| Custom design and extra features | from 45,000 |

Hosting and domain charges are separate.

## Contact
**Jawad Ahmad**, Peshawar, Pakistan  
Phone / WhatsApp: +92 300 9497664  
Email: jk7018601@gmail.com  
GitHub: [Jawad655](https://github.com/Jawad655)
