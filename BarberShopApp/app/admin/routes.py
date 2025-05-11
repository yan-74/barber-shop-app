from flask import render_template, abort, flash, redirect, url_for, request
import datetime
from models.database import db
from flask_login import current_user
from models.data_classes import Log, User
from app.admin import admin_bp
from app.decorators import accesslvl_required
from .forms import *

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
    flash(f'User: {id} has been deleted', 'success')
    return redirect(url_for('admin.user_dashboard'))

@admin_bp.route('/warn_user/<int:id>')
@accesslvl_required(2)
def warn_user(id):
    db.add_warn_to_user(id)
    user = db.get_user_by_id(id)
    flash(f'User: {id} has been given a warning', 'success')

    if user.get_num_of_warns() > 2:
        db.block_user(id)
    return redirect(url_for('admin.user_details', id=id))

@admin_bp.route('/block_user<int:id>')
@accesslvl_required(2)
def block_user(id):
    '''This function blocks a user based off user ID'''
    user = db.get_user_by_id(id)
    if user.get_is_blocked() == False:
        db.block_user(id)
        flash(f'User: {id} has been blocked', 'success')
    else:
        db.unblock_user(id)
        db.set_warn(id, 0) #Sets warns back to 0 on unblock
        flash(f'User: {id} has been unblocked', 'success')
    return redirect(url_for('admin.user_details', id=id))

@admin_bp.route('/profile/<int:user_id>', methods=['GET', 'POST'])
@accesslvl_required(2)
def admin_edit_profile(user_id):
    user_to_edit = db.get_user_by_id(user_id)
    if not user_to_edit:
        flash("User not found.", "danger")
        return redirect(url_for('admin.user_dashboard'))

    if request.method == 'POST':
        form = ProfileForm()
    else:
        form = ProfileForm(data={
            'name': user_to_edit.get_name(),
            'email': user_to_edit.get_email(),
            'phone': user_to_edit.get_phone(),
            'address': user_to_edit.get_address(),
            'pay_rate': user_to_edit.get_pay_rate(),
            'description': user_to_edit.get_description()
        })

    if form.validate_on_submit():
        user_to_edit.set_phone(form.phone.data)
        user_to_edit.set_address(form.address.data)
        user_to_edit.set_email(form.email.data)
        user_to_edit.set_description(form.description.data)

        if user_to_edit.get_user_role() == "Professional":
            if form.pay_rate.data is not None:
                user_to_edit.set_pay_rate(float(form.pay_rate.data))


        db.update_user(user_to_edit)
        flash('User profile updated!', 'success')
        return redirect(url_for('admin.admin_edit_profile', user_id=user_id))

    return render_template('profile.html', form=form, user_to_edit=user_to_edit)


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
