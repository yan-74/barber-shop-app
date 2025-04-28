from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from models.database import db
from models.data_classes import Report
from app.reports import reports_bp
from datetime import datetime

@reports_bp.route('/reports', methods=['GET', 'POST'])
def list_reports():
    form = ReportsForm()
    reports = db.get_reports()

    if form.validate_on_submit():
        appointment_id = form.appointment_id.data
        title = form.title.data
        score = form.score.data
        feedback = form.feedback.data
        date = datetime.now()

        new_report = Report(
            appointment_id=appointment_id,
            date=date,
            title=title,
            feedback=feedback,
            score=score
        )

        db.add_report(new_report)
        flash(f'Report "{title}" successfully added!', 'success')
        return redirect(url_for('report.list_reports'))

    return render_template('./reports.html', form=form, reports=reports)
       

@reports_bp.route('/reports/<int:report_id>', methods=['GET'])
def report_detail(report_id):
        report = db.get_report(f"report_id = '{report_id}'")
        
        if report:
            return render_template('./report.html', report=report)
        else:
            abort(404, description=f"Report with ID {report_id} not found.")

