from flask_wtf import FlaskForm
from wtforms import SelectField, validators, SubmitField
from wtforms.validators import DataRequired, ValidationError, InputRequired, Optional
from wtforms.fields import DateField
from datetime import date
    
class AppointmentForm(FlaskForm):
    '''Class that represents a appointment form to be used by a member'''
    # Status is open on appointment creation
    # Set default value to today's date
    appointment_date = DateField('Appointment Date', format='%Y-%m-%d', default=date.today, validators=[InputRequired()], render_kw={"min": date.today().strftime('%Y-%m-%d')})
    time_slot = SelectField('Time Slot', choices=[
        ('10:00-11:00', '10:00-11:00'), ('11:00-12:00', '11:00-12:00'), ('12:00-13:00', '12:00-13:00'), ('13:00-14:00', '13:00-14:00'),
        ('14:00-15:00', '14:00-15:00'), ('15:00-16:00', '15:00-16:00'), ('16:00-17:00', '16:00-17:00'), ('17:00-18:00', '17:00-18:00'), ('18:00-19:00', '18:00-19:00')
    ], validators=[InputRequired()])
    professional_id = SelectField('Chosen Professional', coerce=int, validators=[DataRequired()])
    submit = SubmitField('Book Appointment')
    # TO-DO: Create a custom validator to make sure that dates past current day are errors

class EditAppointmentForm(AppointmentForm):
    '''Class that represents a form to edit a specific appointment'''
    # HAVE TO RETYPE FORM FIELDS TO CHANGE TEXT OF SUBMIT BUTTON LOL
    appointment_date = DateField('Appointment Date', format='%Y-%m-%d', validators=[InputRequired()], render_kw={"min": date.today().strftime('%Y-%m-%d')})
    time_slot = SelectField('Time Slot', choices=[
        ('10:00-11:00', '10:00-11:00'), ('11:00-12:00', '11:00-12:00'), ('12:00-13:00', '12:00-13:00'), ('13:00-14:00', '13:00-14:00'),
        ('14:00-15:00', '14:00-15:00'), ('15:00-16:00', '15:00-16:00'), ('16:00-17:00', '16:00-17:00'), ('17:00-18:00', '17:00-18:00'), ('18:00-19:00', '18:00-19:00')
    ])
    professional_id = SelectField('Chosen Professional', coerce=int)
    status = SelectField('Status', choices=[('True', "Open"), ('False', "Closed")])
    submit = SubmitField('Edit Appointment')

class AppointmentFilterForm(FlaskForm):
    professional_id = SelectField('Filter by Professional', coerce=int, validators=[Optional()])
    appointment_date = DateField('Filter by Date', format='%Y-%m-%d', validators=[Optional()])
    submit = SubmitField('Filter')
