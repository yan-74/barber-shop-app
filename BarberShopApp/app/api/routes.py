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

@api_bp.route('/users', methods=['POST'])
@jwt_required()
def create_user():
    data = request.json
    required_fields = ['name', 'phone', 'email', 'pay_rate', 'address', 'password', 'access_lvl', 'user_role']
    if not all(field in data for field in required_fields):
        return jsonify({'error': 'Missing required fields'}), 400
    user = User(None, data['name'], data['phone'], data['email'], data['pay_rate'],
                data['address'], data['password'], data.get('description', ''),
                data['access_lvl'], data['user_role'], data.get('is_blocked', False), data.get('num_of_warns', 0))
    result = db.add_user(user)
    if result == 'success':
        return jsonify({'message': 'user created successfully'}), 201
    elif result == 'email_exists' or result == 'phone_exists':
        return jsonify({'error':'the phone number or email has already been used by another user'}), 409
    else:
        return jsonify({'error': 'failed to create user'}), 500

@api_bp.route('/users/<int:user_id>', methods=['PUT'])
@jwt_required()
def update_user(user_id):
    data = request.json
    user = db.get_user_by_id(user_id)
    if not user:
        return jsonify({'error':'user not found'}), 404
    current_user_id = get_jwt_identity()
    current_user = db.get_user_by_id(int(current_user_id))
    if current_user.get_access_lvl() > 2:
        return jsonify({'error':'access denied'}), 403
    user.set_name(data['name'])
    user.set_phone(data['phone'])
    user.set_email(data['email'])
    user.set_pay_rate(data['pay_rate'])
    user.set_address(data['address'])
    hashed_password = generate_password_hash(data['password'])
    user.set_password(hashed_password)
    user.set_description(data['description'])

    db.update_user(user)
    return jsonify({'status': 'updated', 'user_id': user_id}), 200

@api_bp.route('/users/<int:user_id>', methods=['DELETE'])
@jwt_required()
def delete_user(user_id):
    current_user_id = get_jwt_identity()
    current_user = db.get_user_by_id(int(current_user_id))
    if current_user.get_access_lvl() > 2:
        return jsonify({'error':'access denied'}), 403
    db.delete_user(user_id)
    return jsonify({'status': 'deleted'}), 200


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