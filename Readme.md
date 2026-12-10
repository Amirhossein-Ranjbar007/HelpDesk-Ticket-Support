# HelpDesk Ticket Support System

A full-stack Support Ticket (HelpDesk) system built with **Django REST Framework** and **React**.

## Features

- Phone-based authentication using OTP + JWT
- Role-based access control (Customer, Agent, Admin)
- Full ticket management (create, list, detail, change status, assign)
- Image attachments for tickets
- Nested comments (ability to reply to comments)
- Internal comments (only visible to Agent and Admin)
- Automatic ticket status update when a public comment is posted
- Ticket activity history
- Responsive React frontend (Mobile, Tablet, Desktop)
- Clean UI with White / Green / Black color scheme

## Tech Stack

| Layer          | Technology                       |
|----------------|----------------------------------|
| Backend        | Django 5 + Django REST Framework |
| Authentication | SimpleJWT + Custom OTP           |
| Database       | PostgreSQL                       |
| Frontend       | React 18 + Vite                  |
| Styling        | Custom CSS (Fully Responsive)    |

## Project Structure

```text
HelpDesk-Ticket-Support/
├── config/              # Project settings
├── users/               # Custom User model & Authentication
├── tickets/             # Ticket, Category, Attachment, Activity
├── comments/            # Nested comments system
├── services/            # Helper services
├── frontend/            # React application
├── requirements.txt
└── manage.py
```

## Getting Started

### Backend

```bash
# Create and activate virtual environment
python -m venv venv
source venv/bin/activate          # Linux / macOS
# venv\Scripts\activate           # Windows

# Install dependencies
pip install -r requirements.txt

# Apply migrations
python manage.py makemigrations
python manage.py migrate

# Run the server
python manage.py runserver
```

Backend runs at: `http://localhost:8000`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: `http://localhost:3000`

## User Roles

| Role     | Description                                               |
|----------|-----------------------------------------------------------|
| Customer | Can create and view own tickets and add comments          |
| Agent    | Can manage assigned tickets and write internal comments   |
| Admin    | Full access to all tickets and users                      |

## Main API Endpoints

### Authentication
- `POST /users/register/`
- `POST /users/verify-register`
- `POST /users/login/`
- `POST /users/verify-login/`
- `GET  /users/profile/`

### Tickets
- `POST /tickets/create/`
- `GET  /tickets/`
- `GET  /tickets/<id>/`
- `POST /tickets/<id>/status/`
- `POST /tickets/<id>/assign/`
- `POST /tickets/<id>/attachments/`

### Comments
- `GET  /api/tickets/<ticket_id>/comments/`
- `POST /api/tickets/<ticket_id>/comments/`
- `GET  /api/comments/<id>/`
- `PATCH /api/comments/<id>/`
- `DELETE /api/comments/<id>/`

## Frontend Design

- Primary Color: Green (`#10b981`)
- Dark Color: Black (`#111827`)
- Background: White / Light Gray
- Fully responsive for mobile, tablet and desktop

## License

This project was built for educational and portfolio purposes.

---

# 🎫 سیستم تیکت پشتیبانی (HelpDesk)

سیستم کامل تیکت پشتیبانی ساخته‌شده با **Django REST Framework** و **React**.

## امکانات

- احراز هویت بر اساس شماره تلفن با OTP و JWT
- کنترل دسترسی بر اساس نقش (مشتری، پشتیبان، ادمین)
- مدیریت کامل تیکت (ایجاد، لیست، جزئیات، تغییر وضعیت، تخصیص)
- امکان پیوست تصویر به تیکت
- کامنت‌های تو در تو (امکان پاسخ دادن به کامنت)
- کامنت داخلی (فقط برای پشتیبان و ادمین قابل مشاهده است)
- تغییر خودکار وضعیت تیکت هنگام ثبت کامنت عمومی
- ثبت تاریخچه فعالیت‌های تیکت
- فرانت‌اند React ریسپانسیو (موبایل، تبلت، دسکتاپ)
- رابط کاربری تمیز با رنگ‌های سفید، سبز و مشکی

## تکنولوژی‌ها

| لایه           | تکنولوژی                          |
|----------------|-----------------------------------|
| بک‌اند         | Django 5 + Django REST Framework  |
| احراز هویت     | SimpleJWT + OTP سفارشی            |
| دیتابیس        | PostgreSQL                        |
| فرانت‌اند      | React 18 + Vite                   |
| استایل         | CSS سفارشی (کاملاً ریسپانسیو)     |

## ساختار پروژه

```text
HelpDesk-Ticket-Support/
├── config/              # تنظیمات پروژه
├── users/               # مدل کاربر سفارشی و احراز هویت
├── tickets/             # تیکت، دسته‌بندی، پیوست، فعالیت
├── comments/            # سیستم کامنت تو در تو
├── services/            # سرویس‌های کمکی
├── frontend/            # اپلیکیشن React
├── requirements.txt
└── manage.py
```

## راه‌اندازی

### بک‌اند

```bash
# ساخت و فعال‌سازی محیط مجازی
python -m venv venv
source venv/bin/activate          # لینوکس / مک
# venv\Scripts\activate           # ویندوز

# نصب وابستگی‌ها
pip install -r requirements.txt

# اعمال مایگریشن‌ها
python manage.py makemigrations
python manage.py migrate

# اجرای سرور
python manage.py runserver
```

سرور بک‌اند روی آدرس زیر اجرا می‌شود:  
`http://localhost:8000`

### فرانت‌اند

```bash
cd frontend
npm install
npm run dev
```

فرانت‌اند روی آدرس زیر اجرا می‌شود:  
`http://localhost:3000`

## نقش‌های کاربری

| نقش       | توضیحات                                                      |
|-----------|--------------------------------------------------------------|
| مشتری     | می‌تواند تیکت ایجاد کند، تیکت‌های خودش را ببیند و کامنت بگذارد |
| پشتیبان   | می‌تواند تیکت‌های تخصیص‌یافته را مدیریت کند و کامنت داخلی بنویسد |
| ادمین     | دسترسی کامل به تمام تیکت‌ها و کاربران                        |

## اندپوینت‌های اصلی API

### احراز هویت
- `POST /users/register/`
- `POST /users/verify-register`
- `POST /users/login/`
- `POST /users/verify-login/`
- `GET  /users/profile/`

### تیکت‌ها
- `POST /tickets/create/`
- `GET  /tickets/`
- `GET  /tickets/<id>/`
- `POST /tickets/<id>/status/`
- `POST /tickets/<id>/assign/`
- `POST /tickets/<id>/attachments/`

### کامنت‌ها
- `GET  /api/tickets/<ticket_id>/comments/`
- `POST /api/tickets/<ticket_id>/comments/`
- `GET  /api/comments/<id>/`
- `PATCH /api/comments/<id>/`
- `DELETE /api/comments/<id>/`

## طراحی فرانت‌اند

- رنگ اصلی: سبز (`#10b981`)
- رنگ تیره: مشکی (`#111827`)
- پس‌زمینه: سفید / خاکستری روشن
- کاملاً ریسپانسیو برای موبایل، تبلت و دسکتاپ

## مجوز

این پروژه برای اهداف آموزشی و استفاده در رزومه ساخته شده است.
