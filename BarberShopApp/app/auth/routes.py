from flask import Blueprint, flash, redirect, render_template, request, url_for, abort
from flask_login import login_required, login_user, logout_user
from .forms import LoginForm, RegisterationClientForm, RegisterationProfessionalForm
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
    return render_template('Login.html', form=form)


@auth_bp.route('/Logout', methods=['GET', 'POST'])
def logout():
   logout_user()
   flash('You have been logged out', 'success')
   return redirect(url_for('main.home'))


@auth_bp.route('/Register', methods=['GET', 'POST'])
def register():
    form = RegisterationClientForm()
    if form.validate_on_submit():
        new_client = User(None, form.name.data, form.phone.data, form.email.data, None, form.address.data, form.password.data, form.description.data, 3, "client", False, 0)
        if db.add_user(new_client):
            flash('Registeration successful, please login', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('Email already exists', 'danger')
    return render_template('Register.html', form = form)

@auth_bp.route('/RegisterProfessional', methods=['GET', 'POST'])
def register_professional():
    form = RegisterationProfessionalForm()
    if form.validate_on_submit():
        new_professional = User(None, form.name.data, form.phone.data, form.email.data, form.pay_rate.data, form.address.data, form.password.data, form.description.data, 3, "Professional", False, 0)
        if db.add_user(new_professional):
            flash('Registeration successfull, please login', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('Email already exists', 'danger')
    return render_template('RegisterProfessional.html', form = form)

def redirect_on_login(user):
    '''This function is used to handle where does a logged in user go depending on access lvl'''
    user_access_lvl = user.get_access_lvl()
    match user_access_lvl:
        case 0:
            # redirect("admin.admin_home") (WIP)
            pass
        case 1:
            return redirect(url_for("admin.appointment_dashboard"))
        case 2:
           return redirect(url_for('admin.user_dashboard'))
        case _:
            return redirect(url_for('main.home'))
        