from flask_wtf import FlaskForm
from wtforms import PasswordField, StringField, IntegerField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, AnyOf, NumberRange, EqualTo

class RegisterationForm(FlaskForm):
    name = StringField('name', validators=[DataRequired(), Length(min=3, max=20)])
    phone = StringField('phone', validators=[DataRequired(), Length(min=10, max=10)]) # xxx-xxx-xxxx if we're doing phone numbers
    address = StringField('address', validators=[DataRequired(), Length(min=3, max=100)])
    email = StringField('email', validators=[DataRequired(), Length(min=3, max=50)])
    description = StringField('description', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')


class LoginForm(FlaskForm):
    email = StringField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    submit = SubmitField('Login')
