import decimal
from flask_wtf import FlaskForm
from wtforms import DecimalField, IntegerField, SelectField, TextAreaField, validators, SubmitField
from wtforms.fields import DateField

class ProductForm(FlaskForm):
    product_name = SelectField('Product Name', coerce=int, validators=[validators.DataRequired()])
    product_price = DecimalField('Product Price', validators=[validators.DataRequired()], places=2, rounding=decimal.ROUND_HALF_UP)
    product_quantity = IntegerField('Product Quantity', validators=[validators.DataRequired()])
    product_description = TextAreaField('Product Description', validators=[validators.DataRequired()])
    submit = SubmitField('Add Product')