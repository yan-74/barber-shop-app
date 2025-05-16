from flask_wtf import FlaskForm
from flask_wtf.file import FileAllowed, FileField
from wtforms import StringField, SubmitField, DecimalField
from wtforms.validators import DataRequired, Length, NumberRange, Optional
import decimal

class ProfileForm(FlaskForm):
    phone = StringField('phone', validators=[Length(min=10, max=10)])
    address = StringField('address', validators=[Length(min=3, max=100)])
    pay_rate = DecimalField('pay rate', validators=[Optional(),  NumberRange(min=16.10)], places=2, rounding=decimal.ROUND_HALF_UP)
    email = StringField('email', validators=[Length(min=3, max=50)])
    description = StringField('description')
    submit = SubmitField('Update Profile')
    profile_pic = FileField("Profile Picture", validators=[
        FileAllowed(['jpg', 'jpeg', 'png', 'gif'])
    ])
    

class AdminPanel(FlaskForm):
    warn_button = SubmitField('WARN')
    block_button = SubmitField('BLOCK')
    delete_button = SubmitField('DELETE')
    
