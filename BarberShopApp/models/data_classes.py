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
    
    def __str__(self):
        return f'''
                ID: {self.report_id}, Appointment: ({self.appointment_id})
                Date: {self.date}, Title: {self.title}
                '''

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
    def __init__(self, user_id, name, phone, email, pay_rate, address, password, description, access_lvl, user_role, is_blocked, num_of_warns, profile_pic=None):
        self.__user_id = user_id
        self.__name = name
        self.__phone = phone
        self.__address = address
        self.__pay_rate = pay_rate
        self.__email = email
        self.__description = description
        self.__password = password
        self.__access_lvl = access_lvl
        self.__user_role = user_role
        self.__is_blocked = is_blocked
        self.__num_of_warns = num_of_warns
        self.__profile_pic = profile_pic



    def __str__(self):
        return f"ID: {self.__user_id}, Full Name: {self.__name}, Role: {self.__user_role}"

    def get_id(self):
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

    
    def get_is_blocked(self):
        return self.__is_blocked
    

    def get_num_of_warns(self):
        return self.__num_of_warns
    
    
    def get_profile_pic(self):
        return self.__profile_pic

    def set_name(self, name):
        self.__name = name

    def set_phone(self, phone):
        self.__phone = phone

    def set_address(self, address):
        self.__address = address

    def set_pay_rate(self, pay_rate):
        self.__pay_rate = pay_rate

    def set_email(self, email):
        self.__email = email

    def set_description(self, description):
        self.__description = description

    def set_password(self, password):
        self.__password = password

    def set_access_lvl(self, access_lvl):
        self.__access_lvl = access_lvl

    def set_user_role(self, user_role):
        self.__user_role = user_role

    def set_is_blocked(self, is_blocked):
        self.__is_blocked = is_blocked

    def set_num_of_warns(self, num_of_warns):
        self.__num_of_warns = num_of_warns

    def set_profile_pic(self, profile_pic):
        self.__profile_pic = profile_pic


class Log:
    def __init__(self, user_id, user_name, date, description, user_access_lvl, log_id=None):
        self.log_id = log_id
        self.user_id = user_id
        self.user_name = user_name
        self.date = date
        self.description = description
        self.user_access_lvl = user_access_lvl
    
    def __str__(self):
        return f'{self.description}'
    
    def get_user_id(self):
        return self.user_id
    
    def get_user_name(self):
        return self.user_name
    
    def get_date(self):
        return self.date
    
    def get_description(self):
        return self.description
    
    def get_user_access_lvl(self):
        return self.user_access_lvl
    
    def get_log_id(self):
        return self.log_id


class Product(UserMixin):
    def __init__(self, product_id, name, price, description, quantity):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.description = description
        self.quantity = quantity
