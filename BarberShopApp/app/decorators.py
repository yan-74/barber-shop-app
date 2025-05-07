from functools import wraps
from flask_login import current_user
from flask import abort
from models.database import db

def accesslvl_required(required_lvl):
    def decorator(func):
        @wraps(func)
        def wrapper(*args,**kwargs):
            if current_user.is_authenticated:
                user = db.get_user_by_id(current_user.get_id())
                if user.get_access_lvl() < required_lvl or user is None:
                    abort(403, f'Access Denied, this page requires level {required_lvl} access')
            else:
                abort(401, 'You must be a logged in user with the correct access permission to access this page')
            return func(*args,**kwargs)
        return wrapper
    return decorator