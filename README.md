# فروشگاه برنج طبرستان - نمونه پروژه پایتون (Flask)

این پروژه نمونه یک فروشگاه برنج (بدون لیست محصولات) است که تمام ویژگی‌های پایه یک سایت فروشگاهی را دارد:
- ثبت‌نام و ورود کاربران (Member)
- ورود مدیر (Admin)
- داشبورد کاربر و داشبورد مدیر
- مدیریت کاربران و تنظیمات سایت در پنل ادمین
- ساختار امن با CSRF و هش کردن رمز عبور
- پایگاه داده SQLite

## نحوه اجرا (Linux / macOS / WSL / Windows PowerShell)
1. ساخت و فعال‌سازی venv:
```bash
python -m venv venv
# Linux/macOS
source venv/bin/activate
# Windows (PowerShell)
venv\Scripts\Activate.ps1
```
2. نصب وابستگی‌ها:
```bash
pip install -r requirements.txt
```
3. مقداردهی متغیر محیطی (اختیاری) و اجرای اپ:
```bash
export FLASK_APP=run.py
export FLASK_ENV=development
flask run
```
یا ساده:
```bash
python run.py
```
4. آدرس پیش‌فرض: http://127.0.0.1:5000

## حساب مدیر پیش‌فرض
اگر پایگاه داده خالی باشد، با اجرای `python run.py` یک کاربر admin نمونه ساخته خواهد شد:
- ایمیل: admin@example.com
- رمز: Admin123!

---
فایل‌ها:
- `app.py` : اپلیکیشن و رجیستر بلوپرینت‌ها
- `models.py` : مدل‌های دیتابیس SQLAlchemy
- `forms.py` : فرم‌های Flask-WTF
- `run.py` : نقطه ورود ساده برای اجرا
- `templates/` : قالب‌های Jinja2
- `static/` : لوگو و فایل‌های ایستا

