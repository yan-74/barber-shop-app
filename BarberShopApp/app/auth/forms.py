from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import PasswordField, StringField, DecimalField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, EqualTo, NumberRange, Optional
import decimal

class RegisterationClientForm(FlaskForm):
    name = StringField('name', validators=[DataRequired(), Length(min=3, max=20)])
    phone = StringField('phone', validators=[DataRequired(), Length(min=10, max=10)]) # xxx-xxx-xxxx if we're doing phone numbers
    address = StringField('address', validators=[DataRequired(), Length(min=3, max=100)])
    #pay rate will appear only for professionals, use javascript to hide if client is chosen
    email = StringField('email', validators=[DataRequired(), Length(min=3, max=50)])
    description = StringField('description', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    profile_pic = FileField("Profile Picture", validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'])
    ])
    submit = SubmitField('Register')

class RegisterationProfessionalForm(RegisterationClientForm):
    pay_rate = DecimalField('pay rate', validators=[DataRequired(), NumberRange(min=16.10)], places=2, rounding=decimal.ROUND_HALF_UP) #2 decimal places, rounding up
    
class LoginForm(FlaskForm):
    email = StringField('email', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    submit = SubmitField('Login')

class ProfileForm(FlaskForm):
    #name = StringField('name', validators=[DataRequired(), Length(min=3, max=20)])
    phone = StringField('phone', validators=[Length(min=10, max=10)])
    address = StringField('address', validators=[Length(min=3, max=100)])
    pay_rate = DecimalField('pay rate', validators=[Optional(),  NumberRange(min=16.10)], places=2, rounding=decimal.ROUND_HALF_UP)
    email = StringField('email', validators=[Length(min=3, max=50)])
    description = StringField('description')
    submit = SubmitField('Update Profile')
    profile_pic = FileField("Profile Picture", validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'])
    ])