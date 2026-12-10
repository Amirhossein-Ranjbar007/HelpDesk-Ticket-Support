# HelpDesk Ticket Support - به‌روزرسانی‌ها

## تغییرات انجام‌شده

### ۱. اپ tickets (تکمیل‌شده)
- مدل‌ها اصلاح و تمیز شدند (رفع تایپو، related_nameها، closed_at و ...)
- مدل `Attachment` برای آپلود تصویر به تیکت
- مدل `TicketActivity` برای تاریخچه تغییرات
- Viewهای کامل:
  - ایجاد تیکت
  - لیست تیکت (با فیلتر نقش)
  - جزئیات تیکت
  - تغییر وضعیت
  - تخصیص تیکت به Agent
  - آپلود پیوست تصویر

### ۲. اپ جدید `comments`
- مدل `Comment` با پشتیبانی از **کامنت تو در تو** (nested replies) از طریق فیلد `parent`
- ارتباط با Ticket و User
- کامنت داخلی (`is_internal`) فقط برای Agent/Admin
- تغییر خودکار وضعیت تیکت هنگام ثبت کامنت عمومی:
  - Agent → `waiting_for_customer`
  - Customer → `in_progress`

### ۳. فرانت‌اند React (ریسپانسیو)
- ساخته‌شده با Vite + React
- رنگ‌ها: سفید، سبز (`#10b981`)، مشکی
- صفحات:
  - ورود / ثبت‌نام با OTP
  - لیست تیکت‌ها
  - ایجاد تیکت + آپلود تصویر
  - جزئیات تیکت + کامنت و پاسخ به کامنت
- کاملاً ریسپانسیو برای موبایل، تبلت و دسکتاپ

## نحوه اجرا

### بک‌اند
```bash
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

### فرانت‌اند
```bash
cd frontend
npm install
npm run dev
```

سپس به `http://localhost:3000` بروید.

## نکات
- برای تست OTP، کد در پاسخ API برگردانده می‌شود (otp_for_test).
- CORS برای توسعه فعال است.
- MEDIA برای آپلود تصاویر تنظیم شده.
