from flask_wtf import FlaskForm
from wtforms import SelectField, validators, SubmitField
from wtforms.fields import DateField

class AppointmentForm(FlaskForm):
    '''Class that represents a appointment for to be used by a memeber'''
    # Status is open on appointment creation
    appointment_date = DateField('Appointment Date', format='%Y-%m-%d', validators=[validators.DataRequired()])
    time_slot = SelectField('Time Slot', choices=[
        ('10:00-11:00', '10:00-11:00'), ('11:00-12:00', '11:00-12:00'), ('12:00-13:00', '12:00-13:00'), ('13:00-14:00', '13:00-14:00'),
        ('14:00-15:00', '14:00-15:00'), ('15:00-16:00', '15:00-16:00'), ('16:00-17:00', '16:00-17:00'), ('17:00-18:00', '17:00-18:00'), ('18:00-19:00', '18:00-19:00')
    ], validators=[validators.DataRequired()])
    professional_id = SelectField('Chosen Professional', coerce=int,  validators=[validators.DataRequired()])
    submit = SubmitField('Book Appointment')
    # TO-DO: Create a custom validator to make sure that dates past current day are errors