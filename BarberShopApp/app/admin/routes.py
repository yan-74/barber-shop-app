from flask import render_template, abort, flash, redirect, url_for
from models.database import db
from flask_login import current_user
from models.data_classes import User
from app.admin import admin_bp
from app.decorators import accesslvl_required

@admin_bp.route('/user_dashboard')
# @accesslvl_required(2)
def user_dashboard():
    list_of_users = db.get_all_users()
    return render_template("user_dashboard.html", list_of_users=list_of_users)

@admin_bp.route('/appointment_dashboard')
# @accesslvl_required(1)
def appointment_dashboard():
    list_of_appointments = db.get_appointments()
    return render_template('appointment_dashboard.html', list_of_appointments=list_of_appointments)
def createAdmin():
    return

