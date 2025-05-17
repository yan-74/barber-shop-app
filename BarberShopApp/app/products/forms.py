import decimal
from flask_wtf import FlaskForm
from wtforms import DecimalField, IntegerField, SelectField, TelField, TextAreaField, validators, SubmitField
from wtforms.fields import DateField

class ProductForm(FlaskForm):
    product_name = TelField('Product Name', validators=[validators.DataRequired()])
    product_price = DecimalField('Product Price', validators=[validators.DataRequired()], places=2, rounding=decimal.ROUND_HALF_UP)
    product_quantity = IntegerField('Product Quantity', validators=[validators.DataRequired()])
    product_description = TextAreaField('Product Description', validators=[validators.DataRequired()])
    submit = SubmitField('Add Product')

class EditProductForm(ProductForm): #Non required form fields so that you can just change one field at a time
    product_name = TelField('Product Name', validators=[validators.Optional()])
    product_price = DecimalField('Product Price', places=2, rounding=decimal.ROUND_HALF_UP, validators=[validators.Optional()])
    product_quantity = IntegerField('Product Quantity', validators=[validators.Optional()])
    product_description = TextAreaField('Product Description', validators=[validators.Optional()])
    submit = SubmitField('Edit Product')
