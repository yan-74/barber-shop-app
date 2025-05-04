from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DecimalField
from wtforms.validators import DataRequired, Length, NumberRange
import decimal

class ClientProfileForm(FlaskForm):
    phone = StringField('phone', validators=[DataRequired(), Length(min=10, max=10)]) # xxx-xxx-xxxx if we're doing phone numbers
    address = StringField('address', validators=[DataRequired(), Length(min=3, max=100)])
    #photo browse from computer
    email = StringField('email', validators=[DataRequired(), Length(min=3, max=50)])
    submit = SubmitField('Update Account')


class ProfessionalProfileForm(ClientProfileForm):
    phone = StringField('phone', validators=[DataRequired(), Length(min=10, max=10)]) # xxx-xxx-xxxx if we're doing phone numbers
    address = StringField('address', validators=[DataRequired(), Length(min=3, max=100)])
    pay_rate = DecimalField('pay rate', validators=[DataRequired(), NumberRange(min=16.10)], places=2, rounding=decimal.ROUND_HALF_UP) #2 decimal places, rounding up
    #photo browse from computer
    email = StringField('email', validators=[DataRequired(), Length(min=3, max=50)])
    submit = SubmitField('Update Account')

class AdminPanel(FlaskForm):
    warn_button = SubmitField('WARN')
    block_button = SubmitField('BLOCK')
    delete_button = SubmitField('DELETE')
    
