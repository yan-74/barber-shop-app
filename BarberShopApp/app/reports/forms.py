from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DecimalField, IntegerField
from wtforms.validators import DataRequired, Length, NumberRange

class ReportsForm(FlaskForm):
    appointment_id = IntegerField('Appointment ID', validators=[DataRequired()])
    title = StringField('title', validators=[DataRequired(), Length(min=1, max=50)])
    score = DecimalField('score', validators=[DataRequired(), NumberRange(min=1.0, max=5.0)], places=1) 
    feedback = StringField('feedback', validators=[DataRequired(), Length(max=500)])
    submit = SubmitField('Create Report')
