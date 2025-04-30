import os
import psycopg2
from Config import Config 
from flask_bcrypt import Bcrypt
from models.data_classes import User, Report, Appointment

bcrypt = Bcrypt()
class Database:
    def __init__(self, autocommit=True):
        self.__connection = self.__connect()
        self.__connection.autocommit = autocommit
        self.cursor = self.__connection.cursor()

    def __connect(self):
        conf = Config()
        return psycopg2.connect(dbname=conf.DATABASE_NAME, user=conf.DATABASE_USER, password=conf.DATABASE_PASSWORD, host=conf.DATABASE_HOST)

    def __reconnect(self):
        try:
            self.close()
        except psycopg2.Error as f:
            pass
        self.__connection = self.__connect()
     # ----------------------------------
    def  db_conn (self): 
        return self.__connection
     # ----------------------------------
    def close(self):
        '''Closes the connection'''
        if self.__connection is not None:
            self.__connection.close()
            self.__connection = None
     # ----------------------------------
    def get_cursor(self):
            for i in range(3):
                try:
                    return self.__connection.cursor()
                except Exception as e:
                    # Might need to reconnect
                    self.__reconnect()
     # ----------------------------------
     # -----------------------------------
    def __run_file(self, file_path):
        statement_parts = []
        with self.__connection.cursor() as cursor:
            # pdb.set_trace()
            with open(file_path, 'r') as f:
                for line in f:
                    if line[:2]=='--': continue
                    statement_parts.append(line)
                    if line.strip('\n').strip('\n\r').strip().endswith(';'):
                        statement = "".join( statement_parts).strip().rstrip(';')
                        if statement:
                            try:
                                # pdb.set_trace()
                                cursor.execute(statement)
                            except Exception as e:
                                print(e)
                        statement_parts = []
     # ----------------------------------
    def run_sql_script(self, sql_filename):
        if os.path.exists(sql_filename):
            self.__connect()
            self.__run_file(sql_filename)
            self.close()
        else:
            print('Invalid Path')

    def register_user(self,name, phone, email, pay_rate, address, password, description, user_type):
            """ Registers a new user """
            hashed_password = bcrypt.generate_password_hash(password, rounds=12).decode('utf-8')
            qry = "INSERT INTO users (FULLNAME, PHONE, EMAIL, PAY_RATE, ADDRESS, PASSWORD, DESCRIPTION, USER_TYPE) VALUES (%s, %s, %s, %s, %s, %s)"
            with self.__connection.cursor() as curr:
                try:
                    curr.execute(qry, (name, phone, email, pay_rate, address, hashed_password, description, user_type))
                    return True
                except Exception as e:
                    print(e)
                    return False

    def get_user(self, email):
        username = username.strip()
        qry = "SELECT * FROM users WHERE LOWER(email) = LOWER(%s)"
        with self.__connection.cursor() as curr:
            curr.execute("SELECT username FROM users")
            all_users = curr.fetchall()
            print("Usernames in DB:", all_users)

            curr.execute(qry, (email,))
            res = curr.fetchone()
            print("Query result:", res)

            if res is None:
                return None
            new_user = User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7])
            return new_user
        
    def get_user_by_id(self, user_id):
        qry = "SELECT * FROM users WHERE user_id = %s"
        with self.__connection.cursor() as curr:
            curr.execute(qry, (user_id,))
            res = curr.fetchone()
            if res is None:
                return None
            return User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7])


    def verify_password(self, email, password):
        """ Verifies user credentials """
        user = self.get_user(email)
        if user:
            return bcrypt.check_password_hash(user[7], password) #user[3] is supposed to be the hashed password, might not be correct and number might need to be swiched
        return False
    
    def add_user(self, user):
        try:
            cursor = self.get_cursor()
            query = """
                INSERT INTO users (name, phone, address, pay_rate, email, description, password, user_type)
                VALUES (%s, %s, %s, %s, %s, %s, %s);
            """
            cursor.execute(query, (
                user.name,
                user.phone,
                user.address,
                None,
                user.email,
                user.description,
                user.password,
                user.user_type
            ))
            self.__connection.commit()
        except Exception as e:
            print(f"Error adding user: {e}")
    
    def add_professional(self, professional):
        try:
            cursor = self.get_cursor()
            query = """
                INSERT INTO users (name, phone, address, pay_rate, email, description, password, user_type)
                VALUES (%s, %s, %s, %s, %s, %s, %s);
            """
            cursor.execute(query, (
                professional.name,
                professional.phone,
                professional.address,
                professional.pay_rate,
                professional.email,
                professional.description,
                professional.password,
                professional.user_type
            ))
            self.__connection.commit()
        except Exception as e:
            print(f"Error adding user: {e}")

    def add_report(self, report):
        try:
            cursor = self.get_cursor()
            query = """
                INSERT INTO reports (appointment_id, postdate, title, score, feedback)
                VALUES (%s, %s, %s, %s, %s);
            """
            cursor.execute(query, (
                report.appointment_id,
                report.date,
                report.title,
                report.score,
                report.feedback
            ))
            self.__connection.commit()
        except psycopg2.IntegrityError as e: # looked this up
            self.__connection.rollback()
            raise ValueError("Appointment not found. Please try again.")
        except Exception as e:
            print(f"Error adding report: {e}")

    def get_reports(self):
        try:
            qry = """
                SELECT report_id, appointment_id, postdate, title, score, feedback
                FROM reports;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry)
                res = curr.fetchall()
                reports = []
                for row in res:
                    report = Report(
                        report_id=row[0],
                        appointment_id=row[1],
                        date=row[2],
                        title=row[3],
                        score=row[4],
                        feedback=row[5]
                    )
                    reports.append(report)
                return reports
        except Exception as e:
            print(f"Error fetching reports: {e}")
            return []

    def get_report(self, report_id):
        try:
            qry = """
                SELECT report_id, appointment_id, postdate, title, score, feedback
                FROM reports
                WHERE report_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry, (report_id,))
                row = curr.fetchone()
                return Report(
                    report_id=row[0],
                    appointment_id=row[1],
                    date=row[2],
                    title=row[3],
                    score=row[4],
                    feedback=row[5]
                ) if row else None
        except Exception as e:
            print(f"Error fetching report: {e}")
            return None
        

    def add_appointment(self, appointment):
        try:
            cursor = self.get_cursor()
            query = """
                INSERT INTO appointments (client_id, professional_id, appointment_date, time_slot, status)
                VALUES (%s, %s, %s, %s, %s);
            """
            cursor.execute(query, (
                appointment.client_id,
                appointment.professional_id,
                appointment.appointment_date,
                appointment.time_slot,
                appointment.status
            ))
            self.__connection.commit()
        except Exception as e:
            print(f"Error adding report: {e}")

    def get_appointments(self):
        try:
            qry = """
                SELECT appointment_id, client_id, professional_id, appointment_date, time_slot, status
                FROM appointments;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry)
                res = curr.fetchall()
                appointments = []
                for row in res:
                    appointment = Appointment(
                        appointment_id=row[0],
                        client_id=row[1],
                        professional_id=row[2],
                        appointment_date=row[3],
                        time_slot=row[4],
                        status=row[5]
                    )
                    appointments.append(appointment)
                return appointments
        except Exception as e:
            print(f"Error fetching reports: {e}")
            return []

    def get_appointment(self, appointment_id):
        try:
            qry = """
                SELECT appointment_id, client_id, professional_id, appointment_date, time_slot, status
                FROM appointments
                WHERE appointment_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry, (appointment_id,))
                row = curr.fetchone()
                return Appointment(
                    appointment_id=row[0],
                    client_id=row[1],
                    professional_id=row[2],
                    appointment_date=row[3],
                    time_slot=row[4],
                    status=row[5]
                ) if row else None
        except Exception as e:
            print(f"Error fetching report: {e}")
            return None

db = Database()