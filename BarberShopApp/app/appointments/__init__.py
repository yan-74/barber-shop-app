from flask import Blueprint

appointments_bp = Blueprint('appointment', __name__, template_folder='./templates')

from app.appointments import routes