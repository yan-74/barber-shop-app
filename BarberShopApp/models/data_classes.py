# report class
class Report:
    def __init__(self, appointment_id, date, title, feedback, score, report_id=None):
        self.report_id = report_id
        self.appointment_id = appointment_id
        self.date = date
        self.title = title
        self.feedback = feedback
        self.score = score

# appointment class
class Appointment:
    def __init__(self, client_id, professional_id, appointment_date, time_slot, status, appointment_id=None):
        self.appointment_id = appointment_id
        self.client_id = client_id
        self.professional_id = professional_id
        self.appointment_date = appointment_date
        self.time_slot = time_slot
        self.status = status

# user class
class User:pass