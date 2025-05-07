import os
import psycopg2
from Config import Config 
from flask_bcrypt import Bcrypt
from models.data_classes import Product, User, Report, Appointment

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


    def get_user(self, email):
        qry = "SELECT * FROM users WHERE email = %s"
        with self.__connection.cursor() as curr:
            curr.execute(qry, (email,))
            all_users = curr.fetchall()
            print("Usernames in DB:", all_users)

            curr.execute(qry, (email,))
            res = curr.fetchone()
            print("Query result:", res)

            if res is None:
                return None
            new_user = User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7], res[8], res[9])
            return new_user

        
    def get_all_users(self):
        self.debug_connection_info()
        qry = 'SELECT * FROM users'
        users_obj_list = []
        with self.__connection.cursor() as curr:
            curr.execute(qry)
            users_list = curr.fetchall()
            for user_column in users_list:
                users_obj_list.append(User(user_column[0], user_column[1], user_column[2], user_column[3], user_column[4], 
                                           user_column[5], user_column[6], user_column[7], user_column[8], user_column[9]))
            return users_obj_list

        
    def get_user_by_id(self, user_id):
        qry = "SELECT * FROM users WHERE user_id = %s"
        with self.__connection.cursor() as curr:
            curr.execute(qry, (user_id,))
            res = curr.fetchone()
            if res is None:
                return None
            return User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7], res[8], res[9])


    def verify_password(self, email, password):
        """ Verifies user credentials """
        user = self.get_user(email)
        if user:
            return bcrypt.check_password_hash(user.get_password(), password) 
        return False
    
    def add_user(self, user):
        print("Starting add_user method...")

        try:
            hashed_password = bcrypt.generate_password_hash(user.get_password(), rounds=12).decode('utf-8')
            
            query = """
                INSERT INTO users (fullname, phone, email, pay_rate, address, password, description, access_lvl, user_role)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);
            """
            with self.__connection.cursor() as curr:
                curr.execute(query, (
                    user.get_name(),
                    user.get_phone(),
                    user.get_email(),
                    user.get_pay_rate(),
                    user.get_address(),
                    hashed_password,
                    user.get_description(),
                    user.get_access_lvl(),
                    user.get_user_role()
                ))
                return True
        except Exception as e:
            print(f"Error adding user: {e}")
            return False

    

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
        
    def debug_connection_info(self):
        with self.__connection.cursor() as curr:
            curr.execute("SELECT current_database(), current_user;")
            print("🧠 Connected to DB:", curr.fetchone())

            curr.execute("SHOW search_path;")
            print("🔍 Search path:", curr.fetchone())

            curr.execute("""
                SELECT table_schema, table_name
                FROM information_schema.tables
                WHERE table_name = 'users';
            """)
            print("📋 Found 'users' table in:", curr.fetchall())

    def get_products(self):
        try:
            qry ="SELECT * FROM products"
            with self.__connection.cursor() as curr:
                curr.execute(qry)
                res = curr.fetchall()
                products = []
                for row in res:
                    product = Product(
                        product_id=row[0],
                        name=row[1],
                        description=row[2],
                        price=row[3]
                    )
                    products.append(product)
                return products
        except Exception as e:
            print(f"Error fetching reports: {e}")
            return []
    
    def get_product_by_id(self, product_id):
        try:
            qry = "SELECT * FROM products WHERE product_id = %s"
            with self.__connection.cursor() as curr:
                curr.execute(qry, (product_id,))
                row = curr.fetchone()
                if row is None:
                    return None
                return Product(
                    product_id=row[0],
                    name=row[1],
                    description=row[2],
                    price=row[3]
                ) 
        except Exception as e:
            print(f"Error fetching report: {e}")
            return None
        
    def add_product(self, product):
        try:
            cursor = self.get_cursor()
            query = """
                INSERT INTO products (name, price, description, quantity)
                VALUES (%s, %s, %s, %s);
            """
            cursor.execute(query, (
                product.name,
                product.price,
                product.description,
                product.quantity
            ))
            self.__connection.commit()
        except Exception as e:
            print(f"Error adding report: {e}")
    
    def delete_product(self, product_id):
        try:
            cursor = self.get_cursor()
            query = """
                DELETE FROM products WHERE product_id = %s;
            """
            cursor.execute(query, (product_id,))
            self.__connection.commit()
        except Exception as e:
            print(f"Error adding report: {e}")

db = Database()