from flask import render_template, abort, flash, redirect, url_for, request
from models.database import db
from flask_login import current_user
from models.data_classes import User
from app.admin import admin_bp
from app.decorators import accesslvl_required
from .forms import AdminPanel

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

@admin_bp.route('/user_details/<int:id>', methods=['GET', 'POST'])
@accesslvl_required(2)
def user_details(id):
    admin_panel = AdminPanel()
    context = {'id':id}
    if db.get_user_by_id(id) != None:
        user = db.get_user_by_id(id)
        context.update({'name': user.get_name(), 'address': user.get_address(), 'email': user.get_email(), 'phone': user.get_phone(), 
                        'access_lvl': user.get_access_lvl(), 'role': user.get_user_role(), 'is_blocked': user.get_is_blocked(), 'warnings': user.get_num_of_warns()})
        
    if request.method == 'POST':
        if admin_panel.data['delete_button'] == True:
            return redirect(url_for('admin.delete_user', id = id))
        elif admin_panel.data['block_button'] == True:
             return redirect(url_for('admin.block_user', id = id))
        elif admin_panel.data['warn_button'] == True:
             return redirect(url_for('admin.warn_user', id = id))

    return render_template('user_details.html', context=context , admin_panel=admin_panel)

# User Admin Controls
@admin_bp.route('/delete_user/<int:id>')
@accesslvl_required(2)
def delete_user(id):
    '''This function deletes a user base off id and redirects to the user dashboard'''
    db.delete_user(id)
    flash(f'User: {id} has been deleted')
    return redirect(url_for('admin.user_dashboard'))

@admin_bp.route('/warn_user/<int:id>')
@accesslvl_required(2)
def warn_user(id):
    db.add_warn_to_user(id)
    flash(f'User: {id} has been given a warning')
    return redirect(url_for('admin.user_details', id=id))

@admin_bp.route('/block_user<int:id>')
@accesslvl_required(2)
def block_user(id):
    '''This function blocks a user based off user ID'''
    db.block_user(id)
    flash(f'User: {id} has been blocked')
    return redirect(url_for('admin.user_details', id=id))