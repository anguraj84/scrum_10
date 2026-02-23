from flask import Blueprint, jsonify, request
from src.features.mock_e803a9.feature import MockFeatureFactory

routes = Blueprint('routes', __name__)

@routes.route('/api/todo', methods=['GET'])
def get_todos():
    # Existing functionality for getting todos
    todos = []  # Assume this fetches todos from a data source
    return jsonify(todos)

@routes.route('/api/todo', methods=['POST'])
def create_todo():
    # Existing functionality for creating a todo
    data = request.get_json()
    # Assume this creates a todo in a data source
    return jsonify(data), 201

# New route for the mock feature
@routes.route('/api/mock-feature', methods=['GET'])
def get_mock_feature():
    factory = MockFeatureFactory()
    mock_feature = factory.create()
    return jsonify(mock_feature.to_dict())