import datetime
from flask import render_template, abort, flash, redirect, url_for
from models.database import db
from flask_login import current_user
from models.data_classes import Log, User
from app.admin import admin_bp
from app.decorators import accesslvl_required

@admin_bp.route('/user_dashboard')
@accesslvl_required(2)
def user_dashboard():
    list_of_users = db.get_all_users()
    return render_template("user_dashboard.html", list_of_users=list_of_users)

@admin_bp.route('/appointment_dashboard')
@accesslvl_required(1)
def appointment_dashboard():
    list_of_appointments = db.get_appointments()
    return render_template('appointment_dashboard.html', list_of_appointments=list_of_appointments)
def createAdmin():
    return

@admin_bp.route('/user_details/<int:id>')
@accesslvl_required(2)
def user_details(id):
    context = {'id':id}
    if db.get_user_by_id(id) != None:
        user = db.get_user_by_id(id)
        context.update({'name': user.get_name(), 'address': user.get_address(), 'email': user.get_email(), 
                        'phone': user.get_phone(), 'access_lvl': user.get_access_lvl(), 'role': user.get_user_role()})
    return render_template('user_details.html', context=context)


@admin_bp.route('/new_log' )
@accesslvl_required(0)
def new_log(action):
    user_id = current_user.get_user_id()
    user_name = current_user.get_name()
    date = datetime.datetime.now()
    user_access_lvl = current_user.get_access_lvl()
    description = f"{user_name} with access level {user_access_lvl} performed {action} at {date}"
    log = Log(user_id, user_name, date, description, user_access_lvl)
    db.add_log(log)
    return

@admin_bp.route('/logs')
@accesslvl_required(0)
def logs():
    list_of_logs = db.get_logs()
    return render_template('logs.html', list_of_logs=list_of_logs)

@admin_bp.route('/log/<int:id>')
@accesslvl_required(0)
def log_details(id):
    context = {'id':id}
    if db.get_log_by_id(id) != None:
        log = db.get_log_by_id(id)
        context.update({'user_id': log.get_user_id(), 'user_name': log.get_user_name(), 'date': log.get_date(), 
                        'description': log.get_description(), 'access_lvl': log.get_user_access_lvl()})
    return render_template('log_details.html', context=context)