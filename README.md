# Group 2 | Barber Shop Website

## Developers:

- Yan Chi Ng (Project Leader)
- Vinay Sharma
- Yuliia Skrypnichenko
- Francis Pat Mignacca
- Luca Gallay

## Details:
 
 We created a barber shop website using flask where the users can become clients or professsionals by signing up for our services. Our website is handled by three admins who handle users, appointments and all tasks respectively.

 ## Design Choices:

 > Here we have listed the personal choices we made when building the website:

 - We decided not to implement services in the database so that the user can decide for themself when they arrive for the appointment.
 - That's also why we have a price list in the home page for examples of services and their recommended prices, since professionals set their own prices

 - We chose to make the email address the unique identifier instead of having a username, which doesn't really make sense for a barber shop website.
 - We chose to not allow un-logged in users to view all existing bookings, since it didn't make sense to us why strangers could see your bookings.
 - It didn't make sense for memebers to see information on every single user registered to the site so we made it so that only user_admin or the superadmin can do that

 - We also chose to not have a search filter for appointments, it didn't make sense for our project since we decided that appointments don't have titles, so it would be difficult to search for them.
 - We chose to only let logged in users view the details of their own appointments, since it didn't make sense for other people to be able to see your name, appointment time, etc...

 - We decided to allow users to make multiple reports for one appointment, since the restriction didn't make sense for our project.
 

 ## Steps to run:
 
 >If you want to run this on a development server, follow the instructions below:

1) Install vscode and python 3 (if you don't have it)
2) Clone the git repo to the directory of you choice  
```
git clone https://gitlab.com/dawson-cst-cohort-2026/410/section3/vinay/avalonia-lab.git
```
3) make your vscode root directory the BarberShopApp directory

4) Create a venv and activate it
```
py -m venv .venv
```

5) Install the necessary libraries using the requirements.txt file

```
pip install -r requirements.txt
```

6) Create enviroment variables that store your db credentals
```
//These are the env vars
DATABASE_USER
DATABASE_PASSWORD
```  

***NOTE: You need to have the database credentials to access the dc303 postgres database otherwise use localhost to and run the database.sql file***

7) In the terminal that is on the BarberShopApp directory, run:
```
flask run
```

8) Using the information in the stout, run the given url to go the webpage on the browser

Example:
```
 * Serving Flask app 'app\__init__.py'
 * Debug mode: on

WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.
 
 * Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

## Admin Logins:

### User Admin:

> Email: user_manager1@gmail.com  

> Password: 123


### Appointment Admin:

> Email: appoint_manager1@gmail.com  

> Password: 456

### Superadmin:

> Email: nasr@gmail.com 

> Password: abc123

