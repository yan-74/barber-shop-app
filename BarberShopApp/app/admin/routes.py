from flask import render_template, abort, flash, redirect, url_for
from models.database import db
from models.data_classes import User
from app.admin import admin_bp

@admin_bp.route('/user_dashboard')
# @accesslvl_required(2)
def user_dashboard():
    return render_template("user_dashboard.html")

@admin_bp.route('/appointment_dashboard')
# @accesslvl_required(1)
def appointment_dashboard():
    pass

def createAdmin():
    return