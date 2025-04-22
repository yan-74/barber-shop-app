from flask_wtf import FlaskForm
from wtforms import DateTimeField, SelectField, validators

class AppointmentForm(FlaskForm):
    '''Class that represents a appointment for to be used by a memeber'''
    # Status is open on appointment creation
    appointment_date = DateTimeField('Appointment Date', [validators.DataRequired()])
    time_slot = SelectField('Time Slot', [validators.DataRequired()])
    chosen_professional = SelectField('Chosen Professional', [validators.DataRequired()])

    # TO-DO: Create a custom validator to make sure that dates past current day are errors