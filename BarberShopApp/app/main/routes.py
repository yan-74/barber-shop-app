from flask import Blueprint, render_template

main_bp = Blueprint('main', __name__, static_folder='static', template_folder='templates')

@main_bp.route("/")
def home():
    return render_template('home.html')

@main_bp.route("/about")
def about():
    return render_template('about.html')

@main_bp.errorhandler(404)
def page_not_found(e):
    '''renders 404.html template when invalid note or course is provided'''
    return render_template('404.html', e=e), 404

@main_bp.route("/become-barber")
def become_barber():
    return render_template('barber.html')
