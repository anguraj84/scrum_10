from flask import Blueprint, jsonify, request
from src.features.user_notifications import UserNotificationFactory, NotificationObserver

routes = Blueprint('routes', __name__)

# Existing route definitions...

@routes.route('/notify', methods=['POST'])
def notify_user():
    try:
        data = request.json
        user_id = data.get('user_id')
        notification_type = data.get('type')
        
        if not user_id or not notification_type:
            return jsonify({'error': 'Invalid input'}), 400
        
        notification = UserNotificationFactory.create_notification(notification_type)
        observer = NotificationObserver(user_id)
        notification.attach(observer)
        notification.notify()
        
        return jsonify({'status': 'Notification sent'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500