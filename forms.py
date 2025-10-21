from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from models import User
from sqlalchemy.orm import Session
from sqlalchemy import create_engine
import os

DB_URL = os.environ.get('DATABASE_URL') or 'sqlite:///' + os.path.join(os.path.abspath(os.path.dirname(__file__)), 'site.db')
engine = create_engine(DB_URL, connect_args={'check_same_thread': False})

class RegistrationForm(FlaskForm):
    name = StringField('نام', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('ایمیل', validators=[DataRequired(), Email()])
    password = PasswordField('رمز عبور', validators=[DataRequired(), Length(min=6)])
    password2 = PasswordField('تکرار رمز عبور', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('ثبت نام')

    def validate_email(self, field):
        session = Session(engine)
        exists = session.query(User).filter_by(email=field.data.lower()).first()
        session.close()
        if exists:
            raise ValidationError('این ایمیل قبلا ثبت شده است.')

class LoginForm(FlaskForm):
    email = StringField('ایمیل', validators=[DataRequired(), Email()])
    password = PasswordField('رمز عبور', validators=[DataRequired()])
    remember = BooleanField('مرا به خاطر بسپار')
    submit = SubmitField('ورود')
