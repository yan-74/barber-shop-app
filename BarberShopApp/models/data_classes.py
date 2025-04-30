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
class User(UserMixin):
    def __init__(self, id,name, phone, email, address, password, description, pay_rate=None):
        self.id = id
        self.name = name
        self.phone = phone
        self.address = address
        self.pay_rate = pay_rate
        self.email = email
        self.description = description
        self.password = password
        self.access_lvl = 3
        self.user_role = "Client"

    def __str__(self):
        return f"ID: {self.id}, Full Name: {self.name}, Phone: {self.phone}, Address: {self.address}, Pay Rate: {self.pay_rate}, Email: {self.email}, Desc: {self.description}, Password: {self.password}, Access Lvl: {self.access_lvl}, Role: {self.user_role}"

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
        self.user_role = "Professional"
