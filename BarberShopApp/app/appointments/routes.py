from flask import render_template, abort, flash, redirect, url_for, request
from flask_login import login_required, current_user
from .forms import *
from app.reports.forms import ReportsForm
from models.database import db
from models.data_classes import Appointment, User, Report
from app.appointments import appointments_bp
from datetime import date, datetime

@appointments_bp.route('/appointments', methods=['GET', 'POST'])
def list_appointments():
    '''renders all appointments'''

    #get professionals to set dropdown choices
    professionals=get_professionals()
    form = AppointmentFilterForm()
    form.professional_id.choices = [(-1, 'All Professionals')] + [
        (p.get_id(), p.get_name()) for p in professionals
    ]
    
    #set default values for filtering
    selected_prof_id = -1
    selected_date = None

    #get values from form and render list_appointments again with new parameters
    if form.validate_on_submit():
        selected_prof_id = form.professional_id.data
        selected_date = form.appointment_date.data
        return redirect(url_for('appointment.list_appointments', 
                                professional_id=selected_prof_id,
                                appointment_date=selected_date.strftime('%Y-%m-%d') if selected_date else ''))
    
    # Retrieve from query string on GET (after redirect)
    if request.method == 'GET':
        selected_prof_id = request.args.get('professional_id', default=-1, type=int)
        selected_date_str = request.args.get('appointment_date', default=None)
        #check if filter date is in the right format, if not date = none
        if selected_date_str:
            try:
                selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
                form.appointment_date.data = selected_date
            except ValueError:
                selected_date = None
        form.professional_id.data = selected_prof_id

    appointments = db.get_appointments()
    filtered_appointments=[]

    for app in appointments:
        client = db.get_user_by_id(app.client_id)
        professional = db.get_user_by_id(app.professional_id)
        #make sure that appointment date cannot be in the past
        if app.appointment_date < date.today():
            app.status = False
        #Add attributes dynamically to appointment object
        app.client_name = client.get_name()
        app.professional_name = professional.get_name()

        #Only shows appointments that matches the selected professional and date
        #All appointments are shown if no filter is applied
        if (selected_prof_id == -1 or app.professional_id == selected_prof_id) and \
           (selected_date is None or app.appointment_date == selected_date):
            filtered_appointments.append(app)

    return render_template('appointments.html', appointments=filtered_appointments, form=form, can_edit=False, current_user_id=current_user.get_id())

@appointments_bp.route('/my_appointments', methods=['GET', 'POST'])
@login_required
def list_my_appointments():
    '''renders only appointments where the client id = current_user'''
    appointments = db.get_appointments()
    my_appointments = []
    for app in appointments:
        client = db.get_user_by_id(app.client_id)
        professional = db.get_user_by_id(app.professional_id)
        if app.appointment_date < date.today():
            app.status = False
        if app.client_id == current_user.get_id() or app.professional_id == current_user.get_id():
            my_appointments.append(app)
        #Add attributes dynamically to appointment object
        app.client_name = client.get_name()
        app.professional_name = professional.get_name()
    #set form as none since there is no need for filtering
    return render_template('appointments.html', appointments=my_appointments, form=None, can_edit=True, current_user_id=current_user.get_id())

@appointments_bp.route('/new_appointment', methods=['GET', 'POST'])
@login_required
def create_appointment():
    '''renders page for creating an appointment, gets all professionals and sets them as choices for form field'''
    professionals=get_professionals()
    form = AppointmentForm()
    #set choices for professional_id field
    form.professional_id.choices = [
        (p.get_id(), p.get_name()) for p in professionals
    ]

    if form.validate_on_submit():
        try:
            new_appointment = Appointment(
                client_id=current_user.get_id(), #gets client id from current_user
                professional_id=form.professional_id.data,  
                appointment_date=form.appointment_date.data,
                time_slot=form.time_slot.data, 
                status=True #status of new appointment is set to open
            )
            db.add_appointment(new_appointment)
            flash(f'Appointment {new_appointment.appointment_id} successfully created!', 'success')
            return redirect(url_for('appointment.list_my_appointments'))
        
        except ValueError as e:
            flash(str(e), 'danger')

        except Exception as e:
            flash(f"Error: {e}", 'danger')

    return render_template('new_appointment.html', form=form)

@appointments_bp.route('/appointments/<int:appointment_id>', methods=['GET', 'POST'])
def appointment_detail(appointment_id):
        '''renders page for a specific appointment, form shows up for editing that appointment'''
        professionals=get_professionals()

        reports_form = ReportsForm()

        appointment = db.get_appointment(appointment_id)

        edit_form = EditAppointmentForm()
        edit_form.professional_id.choices = [
        (p.get_id(), p.get_name()) for p in professionals
        ]
        #set default of date field to the date of the appointment
        edit_form.appointment_date.default = appointment.appointment_date

        #ensures default values populate the fields
        if request.method == 'GET':
            edit_form.process()

        #CHECK IF APPOINTMENT STATUS IS CLOSED, IF IT IS THEN REPORT BUTTON BECOMES AVAILABLE
        can_make = False
        if appointment.status == False:
            can_make = True

        #editing an appointment
        if edit_form.validate_on_submit():
            try:
                status_value = edit_form.status.data == 'True'
                db.edit_appointment(edit_form.professional_id.data, 
                                    edit_form.appointment_date.data, 
                                    edit_form.time_slot.data, 
                                    status_value, 
                                    appointment_id)
                flash(f'Appointment {appointment_id} successfully edited!', 'success')
                return redirect(url_for('appointment.list_my_appointments'))

            except Exception as e:
                flash(f"Error: {e}", 'danger')

        #adding a review to an appointment
        if reports_form.validate_on_submit():
            try:
                new_report = Report(
                    appointment_id=appointment_id,
                    date=datetime.utcnow().date(),
                    title=reports_form.title.data,
                    feedback=reports_form.feedback.data,
                    score=int(reports_form.score.data)
                )
                db.add_report(new_report)
                flash('Review successfully submitted!', 'success')
                return redirect(url_for('report.list_reports'))
            
            except ValueError as e:
                flash(str(e), 'danger')

            except Exception as e:
                flash(f"Error: {e}", 'danger')
        
        if appointment:
            appointment_client = db.get_user_by_id(appointment.client_id)
            appointment_professional = db.get_user_by_id(appointment.professional_id)

            return render_template('appointment.html', appointment=appointment, client=appointment_client, professional=appointment_professional, edit_form=edit_form, reports_form=reports_form, can_make=can_make)
        else:
            flash("Appointment not found.", "error")
            return redirect(url_for('appointment.list_appointments'))
        
#helper method for getting all professionals from db
def get_professionals():
    professionals = []
    users = db.get_all_users()
    for u in users:
        if u.get_user_role() == "Professional":
            professionals.append(u)
    return professionals
