from flask import Flask, render_template, redirect, url_for, flash, request, abort
from config import Config
from forms import RegistrationForm, LoginForm
from models import Base, User
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from werkzeug.security import generate_password_hash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user, UserMixin
import os

app = Flask(__name__)
app.config.from_object(Config)

# Database setup
engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'], connect_args={'check_same_thread': False})
SessionLocal = sessionmaker(bind=engine)
Base.metadata.create_all(engine)

# Flask-Login setup (we'll wrap SQLAlchemy model into a simple adapter)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

class UserAdapter(UserMixin):
    def __init__(self, user):
        self._user = user

    @property
    def id(self):
        return str(self._user.id)

    @property
    def is_admin(self):
        return self._user.is_admin

    def get_user(self):
        return self._user

@login_manager.user_loader
def load_user(user_id):
    session = SessionLocal()
    user = session.query(User).filter_by(id=int(user_id)).first()
    session.close()
    if user:
        return UserAdapter(user)
    return None

# Create default admin if none exists
def ensure_admin():
    session = SessionLocal()
    admin = session.query(User).filter_by(is_admin=True).first()
    if not admin:
        admin = User(email='admin@example.com', name='مدیر سایت')
        admin.set_password('Admin123!')
        admin.is_admin = True
        session.add(admin)
        session.commit()
    session.close()

ensure_admin()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = RegistrationForm()
    if form.validate_on_submit():
        session = SessionLocal()
        user = User(email=form.email.data.lower(), name=form.name.data)
        user.set_password(form.password.data)
        session.add(user)
        session.commit()
        session.close()
        flash('ثبت‌نام با موفقیت انجام شد. اکنون وارد شوید.', 'success')
        return redirect(url_for('login'))
    return render_template('register.html', form=form)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))
    form = LoginForm()
    if form.validate_on_submit():
        session = SessionLocal()
        user = session.query(User).filter_by(email=form.email.data.lower()).first()
        if user and user.check_password(form.password.data):
            adapter = UserAdapter(user)
            login_user(adapter, remember=form.remember.data)
            flash('خوش آمدید، {}'.format(user.name), 'success')
            session.close()
            next_page = request.args.get('next')
            return redirect(next_page or url_for('index'))
        session.close()
        flash('ایمیل یا رمز عبور نادرست است.', 'danger')
    return render_template('login.html', form=form)

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('شما خارج شدید.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    user = current_user.get_user()
    return render_template('dashboard.html', user=user)

def admin_required(func):
    from functools import wraps
    @wraps(func)
    def decorated_view(*args, **kwargs):
        if not current_user.is_authenticated:
            return login_manager.unauthorized()
        user = current_user.get_user()
        if not user.is_admin:
            abort(403)
        return func(*args, **kwargs)
    return decorated_view

@app.route('/admin')
@admin_required
def admin_index():
    session = SessionLocal()
    users = session.query(User).order_by(User.created_at.desc()).all()
    session.close()
    return render_template('admin/index.html', users=users)

@app.route('/admin/user/<int:user_id>/toggle_admin', methods=['POST'])
@admin_required
def toggle_admin(user_id):
    session = SessionLocal()
    user = session.query(User).filter_by(id=user_id).first()
    if not user:
        session.close()
        flash('کاربر یافت نشد.', 'warning')
        return redirect(url_for('admin_index'))
    user.is_admin = not user.is_admin
    session.commit()
    session.close()
    flash('نقش کاربر بروزرسانی شد.', 'success')
    return redirect(url_for('admin_index'))

# Settings page (example)
@app.route('/admin/settings', methods=['GET','POST'])
@admin_required
def admin_settings():
    if request.method == 'POST':
        # here you'd save settings to a DB or file; we just flash a message
        flash('تنظیمات ذخیره شد (نمونه).', 'success')
    return render_template('admin/settings.html')

# Simple 403 handler
@app.errorhandler(403)
def forbidden(e):
    return render_template('403.html'), 403

# Simple 404 handler
@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
