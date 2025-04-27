from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from models.database import db
from models.data_classes import Appointment
from app.appointments import appointments_bp

@appointments_bp.route('/appointments', methods=['GET', 'POST'])
def list_appointments():
    form = AppointmentForm()
    appointments = db.get_appointments()

    if form.validate_on_submit():
        client_id = form.client_id.data #form needs to get client id somehow
        professional_id = form.professional_id.data  #form currently is select field
        appointment_date = form.appointment_date.data
        time_slot = form.time_slot.data #not implemented
        status = form.status.data #get status from form somehow

        new_appointment = Appointment(
            client_id=client_id,
            professional_id=professional_id,
            appointment_date=appointment_date,
            time_slot=time_slot,
            status=status,
        )

        db.add_appointment(new_appointment)
        flash(f'Appointment successfully created!', 'success')
        return redirect(url_for('report.list_appointments'))

    return render_template('./appointments.html', form=form, appointments=appointments)

@appointments_bp.route('/appointments/<int:appointment_id>', methods=['GET'])
def appointment_detail(appointment_id):
        appointment = db.get_appointment(f"appointment_id = '{appointment_id}'")
        
        if appointment:
            return render_template('./appointment.html', appointment=appointment)
        else:
            abort(404, description=f"Appointment with ID {appointment_id} not found.")