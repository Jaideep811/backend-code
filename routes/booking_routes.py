# from flask import Blueprint, request, jsonify
# from models import db, Booking
# from datetime import datetime

# booking_bp = Blueprint('booking', __name__)

# @booking_bp.route('/book', methods=['POST'])
# def create_booking():
#     data = request.get_json() or {}
#     required = ['name','email','date','time']
#     for r in required:
#         if r not in data or not data[r]:
#             return jsonify({'error': f'Missing field: {r}'}), 400
#     try:
#         bk = Booking(
#             name=data['name'],
#             email=data['email'],
#             date=datetime.fromisoformat(data['date']).date(),
#             time = data.get('time')
#             notes=data.get('notes')
#         )
#         db.session.add(bk)
#         db.session.commit()
#         return jsonify({'booking_id': bk.booking_id}), 201
#     except Exception as e:
#         db.session.rollback()
#         return jsonify({'error': str(e)}), 500

# @booking_bp.route('/bookings', methods=['GET'])
# def list_bookings():
#     bookings = Booking.query.order_by(Booking.created_at.desc()).limit(200).all()
#     return jsonify([b.to_dict() for b in bookings])
# backend/routes/booking_routes.py
from flask import Blueprint, request, jsonify
from models import db, Booking
from datetime import datetime

booking_bp = Blueprint('booking', __name__)

@booking_bp.route('/book', methods=['POST'])
def create_booking():
    data = request.get_json() or {}
    required = ['name', 'email', 'date', 'time']
    
    # Check for missing fields
    for r in required:
        if r not in data or not data[r]:
            return jsonify({'error': f'Missing field: {r}'}), 400

    try:
        # Parse date and time properly
        booking = Booking(
            name=data['name'],
            email=data['email'],
            date=datetime.fromisoformat(data['date']).date(),
            time=datetime.strptime(data['time'], "%H:%M").time(),  # FIX for '14:00'
            notes=data.get('notes')
        )
        db.session.add(booking)
        db.session.commit()
        return jsonify({'booking_id': booking.booking_id}), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


@booking_bp.route('/bookings', methods=['GET'])
def list_bookings():
    try:
        bookings = Booking.query.order_by(Booking.created_at.desc()).all()
        return jsonify([b.to_dict() for b in bookings])
    except Exception as e:
        return jsonify({'error': str(e)}), 500
