import unittest
from src.models.todo import Todo
from src.routes.todo import app
from fastapi.testclient import TestClient

client = TestClient(app)

class TestTodoAPI(unittest.TestCase):

    def setUp(self):
        # Assuming there is a method to clear the database for a clean test environment
        Todo.clear_all()

    def test_create_todo_with_priority(self):
        response = client.post("/todos", json={"title": "Test Todo", "priority": "high"})
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data['title'], "Test Todo")
        self.assertEqual(data['priority'], "high")

    def test_create_todo_without_priority(self):
        response = client.post("/todos", json={"title": "Test Todo"})
        self.assertEqual(response.status_code, 201)
        data = response.json()
        self.assertEqual(data['title'], "Test Todo")
        self.assertEqual(data['priority'], "medium")  # default priority

    def test_get_todos_with_priority(self):
        client.post("/todos", json={"title": "High Priority Todo", "priority": "high"})
        client.post("/todos", json={"title": "Medium Priority Todo", "priority": "medium"})
        client.post("/todos", json={"title": "Low Priority Todo", "priority": "low"})

        response = client.get("/todos?priority=high")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 1)
        self.assertEqual(data[0]['title'], "High Priority Todo")
        self.assertEqual(data[0]['priority'], "high")

    def test_get_all_todos(self):
        client.post("/todos", json={"title": "High Priority Todo", "priority": "high"})
        client.post("/todos", json={"title": "Medium Priority Todo", "priority": "medium"})

        response = client.get("/todos")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 2)

    def test_get_todos_with_invalid_priority(self):
        response = client.get("/todos?priority=urgent")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(len(data), 0)

if __name__ == '__main__':
    unittest.main()