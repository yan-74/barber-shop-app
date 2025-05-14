from flask import Blueprint, flash, redirect, render_template, request, url_for, abort
from flask_login import login_required, login_user, logout_user, current_user
from .forms import *
from models.data_classes import User
from models.database import Database
from app.auth import auth_bp

db = Database()

@auth_bp.route('/Login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = db.get_user(form.email.data)
        if user:
            if user.get_is_blocked() == True:
                flash('This user is blocked', 'danger')
            elif db.verify_password(form.email.data, form.password.data):
                login_user(user)
                flash('Login successful', 'success')
                return redirect_on_login(user)
            else:
                flash('Invalid credentials.', 'danger')
        else:
            flash('Invalid credentials.', 'danger')
    return render_template('Login.html', form=form)


@auth_bp.route('/Logout', methods=['GET', 'POST'])
def logout():
   logout_user()
   flash('You have been logged out', 'success')
   return redirect(url_for('main.home'))

def clientRegistration_form_handler(form):
        new_client = User(None, form.name.data, form.phone.data, form.email.data, None, form.address.data, form.password.data, form.description.data, 3, "client", False, 0)
        result = db.add_user(new_client)
        return result


@auth_bp.route('/Register', methods=['GET', 'POST'])
def register():
    form = RegisterationClientForm()
    if form.validate_on_submit():
        result = clientRegistration_form_handler(form)
        if result == "success":
            flash('Registration successful, please login', 'success')
            return redirect(url_for('auth.login'))
        elif result == "email_exists":
            flash('An account with this email already exists.', 'danger')
        elif result == "phone_exists":
            flash('An account with this phone number already exists.', 'danger')
        else:
            flash('Something went wrong during registration.', 'danger')

    return render_template('Register.html', form=form)

def professionalRegistration_form_handler(form):
    new_professional = User(None, form.name.data, form.phone.data, form.email.data, form.pay_rate.data, form.address.data, form.password.data, form.description.data, 3, "Professional", False, 0)
    result = db.add_user(new_professional)
    return result

@auth_bp.route('/RegisterProfessional', methods=['GET', 'POST'])
def register_professional():
    form = RegisterationProfessionalForm()
    if form.validate_on_submit():
        result = professionalRegistration_form_handler(form)
        if result == "success":
            flash('Registration successful, please login', 'success')
            return redirect(url_for('auth.login'))
        elif result == "email_exists":
            flash('An account with this email already exists.', 'danger')
        elif result == "phone_exists":
            flash('An account with this phone number already exists.', 'danger')
        else:
            flash('Something went wrong during registration.', 'danger')
    return render_template('RegisterProfessional.html', form = form)

def redirect_on_login(user):
    '''This function is used to handle where does a logged in user go depending on access lvl'''
    user_access_lvl = user.get_access_lvl()
    match user_access_lvl:
        case 0:
            return redirect(url_for("admin.home"))
        case 1:
            return redirect(url_for("admin.appointment_dashboard"))
        case 2:
           return redirect(url_for('admin.user_dashboard'))
        case _:
            return redirect(url_for('main.home'))
        
@auth_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        form = ProfileForm()
    else:
        form = ProfileForm(data={
            'name': current_user.get_name(),
            'email': current_user.get_email(),
            'phone': current_user.get_phone(),
            'address': current_user.get_address(),
            'pay_rate': current_user.get_pay_rate(),
            'description': current_user.get_description()
        })

    if form.validate_on_submit():
        current_user.set_name(form.name.data)
        current_user.set_phone(form.phone.data)
        current_user.set_address(form.address.data)
        if current_user.get_user_role() != "client":
            current_user.set_pay_rate(float(form.pay_rate.data))
        current_user.set_email(form.email.data)
        current_user.set_description(form.description.data)

        current_user.update_user()
        flash('Profile updated!', 'success')

    return render_template('profile.html', form=form)
