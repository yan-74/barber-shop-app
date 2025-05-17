from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from app.reports.forms import ReportsForm
from models.database import db
from models.data_classes import Report
from app.reports import reports_bp
from datetime import datetime
from flask_login import login_required, current_user

@reports_bp.route('/reports', methods=['GET', 'POST'])
def list_reports():
    reports = db.get_reports()
    return render_template('Reports.html', reports=reports)
       

@reports_bp.route('/reports/<int:report_id>', methods=['GET', 'POST'])
def report_detail(report_id):
    report = db.get_report(report_id)
    form = ReportsForm()

    if form.validate_on_submit():
        try:
            db.edit_report(form.title.data,
                           form.score.data,
                           form.feedback.data,
                           report_id)
            flash(f'Report {report_id} successfully edited!', 'success')
            return redirect(url_for('report.list_reports'))

        except Exception as e:
            flash(f"Error: {e}", 'danger')

    if report:
        return render_template('Report.html', form=form, report=report)
    else:
        flash("Review not found.", "error")
        return redirect(url_for('report.list_reports'))


@reports_bp.route('/my_reports', methods=['GET'])
@login_required
def list_my_reports():
    all_reports = db.get_reports()
    my_reports = []
    for report in all_reports:
        appointment = db.get_appointment(report.appointment_id)
        if appointment and appointment.client_id == current_user.get_id():
            my_reports.append(report)

    return render_template('Reports.html', reports=my_reports)
