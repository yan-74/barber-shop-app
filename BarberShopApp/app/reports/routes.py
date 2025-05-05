from flask import render_template, abort, flash, redirect, url_for
from .forms import *
from models.database import db
from models.data_classes import Report
from app.reports import reports_bp
from datetime import datetime

@reports_bp.route('/reports', methods=['GET', 'POST'])
def list_reports():
    reports = db.get_reports()
    return render_template('reports.html', reports=reports)
       

@reports_bp.route('/reports/<int:report_id>')
def report_detail(report_id):
    report = db.get_report(report_id)
    if report:
        return render_template('report.html', report=report)
    else:
        flash("Review not found.", "error")
        return redirect(url_for('report.list_reports'))


