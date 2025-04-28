from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DecimalField, IntegerField, TextAreaField
from wtforms.validators import DataRequired, Length, NumberRange

class ReportsForm(FlaskForm):
    appointment_id = IntegerField('Appointment ID', validators=[DataRequired()])
    title = StringField('Title', validators=[DataRequired(), Length(min=1, max=50)])
    score = DecimalField('Score (1-5)', validators=[DataRequired(), NumberRange(min=1.0, max=5.0)], places=1) 
    feedback = TextAreaField('Feedback (max. 1,000 characters)', validators=[DataRequired(), Length(max=1000)])
    submit = SubmitField('Submit')
