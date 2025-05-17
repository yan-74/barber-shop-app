import os
import psycopg2
from Config import Config 
from flask_bcrypt import Bcrypt
from models.data_classes import Product, User, Report, Appointment, Log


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
            new_user = User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7], res[8], res[9], res[10], res[11], res[12])
            return new_user

        
    def get_all_users(self):
        qry = 'SELECT * FROM users ORDER BY user_id'
        users_obj_list = []
        with self.__connection.cursor() as curr:
            curr.execute(qry)
            users_list = curr.fetchall()
            for user_column in users_list:
                users_obj_list.append(User(user_column[0], user_column[1], user_column[2], user_column[3], user_column[4], user_column[5], 
                                           user_column[6], user_column[7], user_column[8], user_column[9], user_column[10], user_column[11], user_column[12]))
            return users_obj_list

        
    def get_user_by_id(self, user_id):
        qry = "SELECT * FROM users WHERE user_id = %s"
        with self.__connection.cursor() as curr:
            curr.execute(qry, (user_id,))
            res = curr.fetchone()
            if res is None:
                return None
            return User(res[0], res[1], res[2], res[3], res[4], res[5], res[6], res[7], res[8], res[9], res[10], res[11], res[12])

    # updates user info (profile)
    def update_user(self, user):
        try:
            qry = """
                UPDATE users
                SET fullname = %s,
                    phone = %s,
                    email = %s,
                    pay_rate = %s,
                    address = %s,
                    password = %s,
                    description = %s,
                    profile_pic = %s
                WHERE user_id = %s;
            """
            with self.db_conn().cursor() as cursor:
                cursor.execute(qry, (
                    user.get_name(),
                    user.get_phone(),
                    user.get_email(),
                    user.get_pay_rate(),
                    user.get_address(),
                    user.get_password(),
                    user.get_description(),
                    user.get_profile_pic(),
                    user.get_id()
                ))
                self.__connection.commit()
        except Exception as e:
            print(f"Error updating user: {e}")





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
                INSERT INTO users (fullname, phone, email, pay_rate, address, password, description, access_lvl, user_role, is_blocked, num_of_warns, profile_pic)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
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
                    user.get_user_role(),
                    user.get_is_blocked(),
                    user.get_num_of_warns(),
                    user.get_profile_pic()
                ))
                return "success"
        except Exception as e:
            if 'phone' in str(e).lower():
                return "phone_exists"
            elif 'email' in str(e).lower():
                return "email_exists"
            return "other_error"
        
    # adds a new review to the site and DB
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

    # fetches all review from DB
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

    # gets a review by its ID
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
    
    def get_reports_by_appointment(self, appointment_id):
        try:
            qry = """
                SELECT report_id, appointment_id, postdate, title, score, feedback
                FROM reports
                WHERE appointment_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry, (appointment_id,))
                res = curr.fetchall()
                reports=[]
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
            print(f"Error fetching report: {e}")
            return None

    def edit_report(self, new_title, new_score, new_feedback, report_id):
        try:
            qry = """
                UPDATE reports
                SET title = %s,
                    score = %s,
                    feedback = %s
                WHERE report_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry, (new_title, new_score, new_feedback, report_id))
                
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
                FROM appointments ORDER BY appointment_id;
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
        
    def edit_appointment(self, new_professional_id, new_appointment_date, new_time_slot, new_status, appointment_id):
        try:
            qry = """
                UPDATE appointments
                SET professional_id = %s,
                    appointment_date = %s,
                    time_slot = %s,
                    status = %s
                WHERE appointment_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(qry, (new_professional_id, new_appointment_date, new_time_slot, new_status, appointment_id))
                
        except Exception as e:
            print(f"Error fetching report: {e}")
            return None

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
                        price=row[2],
                        description=row[3],
                        quantity=row[4]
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
                    price=row[2],
                    description=row[3],
                    quantity=row[4]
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
            print(f"Error adding product: {e}")
    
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

    def edit_product(self, new_name, new_price, new_description, new_quantity, product_id): #Admin edits the products quantity, name, description and price 
        try:
            query = """
                UPDATE products
                SET name = %s,
                    price = %s,
                    description = %s,
                    quantity = %s
                WHERE product_id = %s;
            """
            with self.db_conn().cursor() as curr:
                curr.execute(query, (new_name, new_price, new_description, new_quantity, product_id))
                
        except Exception as e:
            print(f"Error updating product: {e}")
            return None

    def buy_product(self, product_id): #Buy a product, reduces its quantity by 1
        try:
            cursor = self.get_cursor()

            query1 = """
                SELECT quantity
                FROM products
                WHERE product_id = %s;
            """
            cursor.execute(query1, (product_id,))
            quantity = cursor.fetchone()

            if quantity is None or quantity[0] <= 0:
                return False
            else:
            
                query2 = """
                    UPDATE products
                    SET quantity = quantity - 1
                    WHERE product_id = %s;
                """
                cursor.execute(query2, (product_id,))
                self.__connection.commit()
                return True
        except Exception as e:
            print(f"Error buying product: {e}")

    def delete_user(self, id):
        '''Deletes a specific user based off the id off the db'''
        qry = 'CALL delete_user(%s)'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    def block_user(self, id):
        '''Updates the is_blocking column in the db to true'''
        qry = 'UPDATE users SET is_blocked = TRUE WHERE user_id = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    def unblock_user(self, id):
        qry = 'UPDATE users SET is_blocked = FALSE WHERE user_id = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    def add_warn_to_user(self, id):
        '''Increments the num_of_users column for the specific user by 1'''
        qry = 'UPDATE users SET num_of_warns = num_of_warns + 1 WHERE user_id = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    def delete_appointment(self, id):
        '''Deletes a specific appointment based off the id off the db'''
        qry = 'DELETE FROM appointments WHERE APPOINTMENT_ID = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    def delete_report(self, id):
        '''Deletes a specific report based off the id off the db'''
        qry = 'DELETE FROM reports WHERE REPORT_ID = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (id,))

    
    def set_warn(self, id, amt_of_warns):
        '''Set the num_of_users column for the specific user'''
        qry = 'UPDATE users SET num_of_warns = %s WHERE user_id = %s'
        cursor = self.get_cursor()
        cursor.execute(qry, (amt_of_warns, id))
    
    def add_log(self, log): #Logs are for when a super admin does an action, logs the time and what the action was done on who and by who
        try:
            with self.__connection.cursor() as curr:
                qry = "INSERT INTO logs (user_id, user_name, log_date, log_description, user_access_lvl) VALUES (%s, %s, %s, %s, %s);"
                curr.execute(qry, (
                    log.get_user_id(),
                    log.get_user_name(),
                    log.get_date(),
                    log.get_description(),
                    log.get_user_access_lvl()
                ))
                self.__connection.commit()
        except Exception as e:
            print(f"Error adding log: {e}")
    
    def get_logs(self): #gets all logs for admins to view what has been done by the other admins 
        try:
            qry = "SELECT * FROM logs;"
            with self.__connection.cursor() as curr:
                curr.execute(qry)
                res = curr.fetchall()
                logs = []
                for row in res:
                    log = Log(
                        log_id=row[0],
                        user_id=row[1],
                        user_name=row[2],
                        date=row[3],
                        description=row[4],
                        user_access_lvl=row[5]
                    )
                    logs.append(log)
                return logs
        except Exception as e:
            print(f"Error fetching logs: {e}")
            return []
    
    def get_log_by_id(self, log_id):
        try:
            qry = "SELECT * FROM logs WHERE log_id = %s;"
            with self.__connection.cursor() as curr:
                curr.execute(qry, (log_id,))
                res = curr.fetchone()
                if res == None:
                    return None
                return Log(
                    log_id=res[0],
                    user_id=res[1],
                    user_name=res[2],
                    date=res[3],
                    description=res[4],
                    user_access_lvl=res[5]
                ) 
        except Exception as e:
            print(f"Error fetching log: {e}")
            return None 
                
db = Database()