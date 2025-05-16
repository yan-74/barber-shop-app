from flask import jsonify, request, render_template
from flask_jwt_extended import jwt_required, get_jwt_identity, create_access_token
from models.database import db
from models.data_classes import User
from app.api import api_bp
from werkzeug.security import generate_password_hash
from datetime import timedelta


# -- DOCS  --
@api_bp.route('/docs', methods=["GET"])
def display_docs():
    return render_template('docs.html')



#-- Error handler --
@api_bp.errorhandler(401)
def handle_401(error):
    return jsonify({'message': 'token is invalid or missing'}), 401



#-- Login --
@api_bp.route('/login', methods=['POST'])
def api_login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')

    user = db.get_user(email)
    if not user or not db.verify_password(email, password):
        return jsonify({"message": "invalid credentials"}), 401

    access_token = create_access_token(
        identity=str(user.get_id()),
        expires_delta=timedelta(hours=1)
    )
    return jsonify(response='login successful', access_token=access_token), 200



#--- User API ---
@api_bp.route('/users', methods=['GET'])
@jwt_required()
def get_users():
    users = db.get_all_users()
    if not users:
        return jsonify({'error':'no users were found'}), 404
    user_list = []
    for user in users:
        user_dict = {
            'user_id': user.get_id(),
            'name': user.get_name(),
            'phone': user.get_phone(),
            'address': user.get_address(),
            'pay_rate': user.get_pay_rate(),
            'email': user.get_email(),
            'description': user.get_description(),
            'access_lvl': user.get_access_lvl(),
            'user_role': user.get_user_role(),
            'is_blocked': user.get_is_blocked(),
            'num_of_warns': user.get_num_of_warns()
            }
        user_list.append(user_dict)
    return jsonify(user_list), 200

@api_bp.route('/users/<int:user_id>', methods=['GET'])
@jwt_required()
def get_user(user_id):
    user = db.get_user_by_id(user_id)
    if not user:
        return jsonify({'error':'user not found'}), 404
    user_dict = {
            'user_id': user.get_id(),
            'name': user.get_name(),
            'phone': user.get_phone(),
            'address': user.get_address(),
            'pay_rate': user.get_pay_rate(),
            'email': user.get_email(),
            'description': user.get_description(),
            'access_lvl': user.get_access_lvl(),
            'user_role': user.get_user_role(),
            'is_blocked': user.get_is_blocked(),
            'num_of_warns': user.get_num_of_warns()
    }
    return jsonify(user_dict), 200

# -- Appointments API --
@api_bp.route('/appointments', methods=['GET'])
@jwt_required()
def get_appointments():
    appointments = db.get_appointments()
    if not appointments:
        return jsonify({'error':'no appointments were found'}), 404
    appointments_list = []
    for appointment in appointments:
        appointments_dict = {
            'appointment_id': appointment.appointment_id,
            'client_id': appointment.client_id,
            'professional_id': appointment.professional_id,
            'appointment_date': appointment.appointment_date,
            'time_slot': appointment.time_slot,
            'status': appointment.status
        }
        appointments_list.append(appointments_dict)
    return jsonify(appointments_list), 200

@api_bp.route('/appointments/<int:appointment_id>', methods=['GET'])
@jwt_required()
def get_appointment(appointment_id):
    appointment = db.get_appointment(appointment_id)
    if not appointment:
        return jsonify({'error':'appointment not found'}), 404
    appointments_dict = {
        'appointment_id': appointment.appointment_id,
        'client_id': appointment.client_id,
        'professional_id': appointment.professional_id,
        'appointment_date': appointment.appointment_date,
        'time_slot': appointment.time_slot,
        'status': appointment.status
        }
    return jsonify(appointments_dict), 200

# -- Products API --
@api_bp.route('/products', methods=['GET'])
@jwt_required()
def get_products():
    products = db.get_products()
    if not products:
        return jsonify({'error':'resources were not found'}),404
    products_list = []
    for product in products:
        products_dict = {
            'product_id':product.product_id,
            'name':product.name,
            'price':product.price,
            'description':product.description,
            'quantity':product.quantity
        }
        products_list.append(products_dict)
    return jsonify(products_list), 200

@api_bp.route('/products/<int:product_id>', methods=['GET'])
@jwt_required()
def get_product(product_id):
    product = db.get_product_by_id(product_id)
    if not product:
        return jsonify({'error':'resources were not found'}), 404
    products_dict = {
        'product_id':product.product_id,
        'name':product.name,
        'price':product.price,
        'description':product.description,
        'quantity':product.quantity
    }
    return jsonify(products_dict), 200
