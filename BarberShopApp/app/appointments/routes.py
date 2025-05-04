from flask import render_template, abort, flash, redirect, url_for
from flask_login import login_required, current_user
from .forms import *
from models.database import db
from models.data_classes import Appointment, User
from app.appointments import appointments_bp

@appointments_bp.route('/appointments', methods=['GET', 'POST'])
def list_appointments():
    '''renders courses.html template and provides courses list as context'''
    appointments = db.get_appointments()
    return render_template('appointments.html', appointments=appointments)

@appointments_bp.route('/new_appointment', methods=['GET', 'POST'])
@login_required
def create_appointment():
    professionals = []
    users = db.get_all_users()
    for u in users:
        print(u.get_name(), u.get_user_role())
        if u.get_user_role() == "Professional":
            professionals.append(u)
    
    form = AppointmentForm()
    #set choices for professional_id field
    form.professional_id.choices = [
        (p.get_id(), p.get_name()) for p in professionals
    ]

    if form.validate_on_submit():
        try:
            new_appointment = Appointment(
                client_id=current_user.get_id(), #gets client id from current_user
                professional_id=form.professional_id.data,  #form currently is select field
                appointment_date=form.appointment_date.data,
                time_slot=form.time_slot.data, #not implemented
                status=True #status of new appointment is set to open
            )
            db.add_appointment(new_appointment)
            flash(f'Appointment successfully created!', 'success')
            return redirect(url_for('appointment.list_appointments'))
        
        except ValueError as e:
            flash(str(e), 'danger')

        except Exception as e:
            flash(f"Error: {e}", 'danger')

    return render_template('new_appointment.html', form=form)

@appointments_bp.route('/appointments/<int:appointment_id>', methods=['GET'])
def appointment_detail(appointment_id):
        appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
        
        if appointment:
            return render_template('./appointment.html', appointment=appointment)
        else:
            flash("Appointment not found.", "error")
            return redirect(url_for('appointment.list_appointments'))