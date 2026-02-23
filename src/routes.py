from flask import Blueprint, jsonify, request
from src.features.user_notification import UserNotificationFactory

routes = Blueprint('routes', __name__)

@routes.route('/api/todo', methods=['GET'])
def get_todos():
    # Existing functionality to get todos
    pass

@routes.route('/api/todo', methods=['POST'])
def create_todo():
    # Existing functionality to create a todo
    pass

@routes.route('/api/notify_user', methods=['POST'])
def notify_user():
    try:
        data = request.json
        user_id = data.get('user_id')
        message = data.get('message')
        
        if not user_id or not message:
            return jsonify({'error': 'Invalid input'}), 400
        
        notification = UserNotificationFactory.create_notification(user_id, message)
        notification.send()
        
        return jsonify({'status': 'Notification sent successfully'}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500