from flask import render_template, abort, flash, redirect, url_for
from flask_login import login_required
from .forms import *
from models.database import db
from models.data_classes import Appointment
from app.appointments import appointments_bp

@appointments_bp.route('/appointments', methods=['GET', 'POST'])
@login_required
def list_appointments():
    form = AppointmentForm()
    appointments = db.get_appointments()

    if form.validate_on_submit():
        try:
            new_appointment = Appointment(
                client_id=form.client_id.data, #form needs to get client id somehow
                professional_id=form.professional_id.data,  #form currently is select field
                appointment_date=form.appointment_date.data,
                time_slot=form.time_slot.data, #not implemented
                status=form.status.data, #get status from form somehow
            )
            db.add_appointment(new_appointment)
            flash(f'Appointment successfully created!', 'success')
            return redirect(url_for('appointments.list_appointments'))
        
        except ValueError as e:
            flash(str(e), 'danger')

        except Exception as e:
            flash(f"Error: {e}", 'danger')


    return render_template('appointments.html', form=form, appointments=appointments)

@appointments_bp.route('/appointments/<int:appointment_id>', methods=['GET'])
def appointment_detail(appointment_id):
        appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
        
        if appointment:
            return render_template('./appointment.html', appointment=appointment)
        else:
            flash("Appointment not found.", "error")
            return redirect(url_for('appointment.list_appointments'))