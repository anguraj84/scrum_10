import unittest
from flask import Flask, jsonify, request
from src.api.todo import create_task, get_task, update_task, delete_task
from src.models.todo import Todo
from unittest.mock import patch

class TestTodoAPI(unittest.TestCase):

    def setUp(self):
        self.app = Flask(__name__)
        self.client = self.app.test_client()
        self.app.config['TESTING'] = True

    @patch('src.api.todo.create_task')
    def test_create_task(self, mock_create_task):
        mock_create_task.return_value = Todo(id=1, title='Test Task', description='Test Description')
        response = self.client.post('/tasks', json={'title': 'Test Task', 'description': 'Test Description'})
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.json['title'], 'Test Task')

    @patch('src.api.todo.get_task')
    def test_get_task(self, mock_get_task):
        mock_get_task.return_value = Todo(id=1, title='Test Task', description='Test Description')
        response = self.client.get('/tasks/1')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['title'], 'Test Task')

    @patch('src.api.todo.update_task')
    def test_update_task(self, mock_update_task):
        mock_update_task.return_value = Todo(id=1, title='Updated Task', description='Updated Description')
        response = self.client.put('/tasks/1', json={'title': 'Updated Task', 'description': 'Updated Description'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json['title'], 'Updated Task')

    @patch('src.api.todo.delete_task')
    def test_delete_task(self, mock_delete_task):
        mock_delete_task.return_value = True
        response = self.client.delete('/tasks/1')
        self.assertEqual(response.status_code, 204)

if __name__ == '__main__':
    unittest.main()