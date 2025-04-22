from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, DecimalField
from wtforms.validators import DataRequired, Length, NumberRange

class ReportsForm(FlaskForm):
    title = StringField('title', validators=[DataRequired(), Length(min=1, max=50)]) # xxx-xxx-xxxx if we're doing phone numbers
    score = DecimalField('score', validators=[DataRequired(), NumberRange(min=1.0, max=5.0)], places=1) 
    feedback = StringField('feedback', validators=[DataRequired(), Length(max=500)])
    submit = SubmitField('Create Report')
