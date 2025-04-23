from flask import Blueprint

appointment = Blueprint('appointment', __name__, template_folder='./templates')

from . import routes