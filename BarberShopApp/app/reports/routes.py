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
        try:
            new_report = Report(
                report_id=None,
                appointment_id=form.appointment_id.data,
                date=datetime.utcnow().date(),
                title=form.title.data,
                feedback=form.feedback.data,
                score=int(form.score.data)
            )
            db.add_report(new_report)
            flash('Review successfully submitted!', 'success')
            return redirect(url_for('report.list_reports'))
        
        except ValueError as e:
            flash(str(e), 'danger')

        except Exception as e:
            flash(f"Error: {e}", 'danger')
        

    return render_template('reports.html', form=form, reports=reports)
       

@reports_bp.route('/reports/<int:report_id>')
def report_detail(report_id):
    report = db.get_report(report_id)
    if report:
        return render_template('report.html', report=report)
    else:
        flash("Review not found.", "error")
        return redirect(url_for('report.list_reports'))


