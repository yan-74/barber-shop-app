from flask import Blueprint

products_bp = Blueprint('product', __name__, template_folder='./templates')

from app.products import routes