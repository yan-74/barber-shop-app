from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user
from .forms import LoginForm, RegisterationClientForm, RegisterationProfessionalForm
from models.data_classes import User, Professional
from models.database import Database
from app.auth import auth_bp

db = Database()

@auth_bp.route('/Login', methods=['GET', 'POST'])
def login():
    form = LoginForm()
    if form.validate_on_submit():
        user = db.get_user(form.email.data)
        if user and db.verify_password(form.email.data, form.password.data):
            login_user(user)
            flash('Login successful', 'success')
            return redirect(url_for('main.Home'))
        else:
            flash('Invalid credentials.', 'danger')
    return render_template('Login.html', form=form)


@auth_bp.route('/Logout', methods=['GET', 'POST'])
def logout():
   logout_user()
   flash('You have been logged out', 'info')
   return redirect(url_for('main.Home'))


@auth_bp.route('/Register', methods=['GET', 'POST'])
def register():
    form = RegisterationClientForm()
    user_type = "Client"
    if form.validate_on_submit():
        if db.register_user(form.name.data, form.phone.data, form.email.data, form.address.data, None, form.password.data, form.description.data, user_type):
            new_client = User(form.name.data, form.phone.data, form.email.data, form.address.data, None, form.password.data, form.description.data, user_type)
            db.add_user(new_client)
            flash('Registeration successfull, please login', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('Email already exists', 'danger')
    return render_template('Register.html', form = form)

@auth_bp.route('/RegisterProfessional', methods=['GET', 'POST'])
def register_professional():
    form = RegisterationProfessionalForm()
    user_type = "Professional"
    if form.validate_on_submit():
        if db.register_user(form.name.data, form.phone.data, form.email.data, form.pay_rate.data, form.address.data, form.password.data, form.description.data, user_type):
            new_professional = Professional(form.name.data, form.phone.data, form.email.data, form.pay_rate.data, form.address.data, form.password.data, form.description.data, user_type)
            db.add_user(new_professional)
            flash('Registeration successfull, please login', 'success')
            return redirect(url_for('auth.login'))
        else:
            flash('Email already exists', 'danger')
    return render_template('Register.html', form = form)

