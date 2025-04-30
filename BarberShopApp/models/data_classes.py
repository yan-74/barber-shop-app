from flask_login import UserMixin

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

    def __str__(self):
        return f'''
                ID: {self.appointment_id}, Client: "NAME"({self.client_id})
                Appointment Date: {self.appointment_date}, STATUS: {self.status}
                '''
        
# user class
class User (UserMixin):
    def __init__(self, user_id, name, phone, email, pay_rate, address, password, description, access_lvl, user_role):
        self.__user_id = user_id
        self.__name = name
        self.__phone = phone
        self.__address = address
        self.__pay_rate = pay_rate
        self.__email = email
        self.__description = description
        self.__password = password
        self.__access_lvl = access_lvl
        self.__user_role = "Client"

    def __str__(self):
        return f"ID: {self.__user_id}, Full Name: {self.__name}, Role: {self.__user_role}"

    def get_user_id(self):
        return self.__user_id
    
    def get_name(self):
        return self.__name
    
    def get_phone(self):
        return self.__phone
    
    def get_address(self):
        return self.__address
    
    def get_pay_rate(self):
        return self.__pay_rate
    
    def get_email(self):
        return self.__email
    
    def get_description(self):
        return self.__description
    
    def get_password(self):
        return self.__password
    
    def get_access_lvl(self):
        return self.__access_lvl
    
    def get_user_role(self):
        return self.__user_role

class Professional(User):
    def __init__(self, name, phone, address, pay_rate, email, description, password, user_id=None):
        super().__init__(name, phone, address, pay_rate, email, description, password, user_id)
        self.user_type = "Professional"
