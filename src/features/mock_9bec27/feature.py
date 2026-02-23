# src/features/mock_9bec27/feature.py

from src.models.todo import Todo
from typing import List, Optional

class TodoRepository:
    def __init__(self):
        self._todos = []

    def add(self, todo: Todo) -> None:
        self._todos.append(todo)

    def get_all(self) -> List[Todo]:
        return self._todos

    def find_by_id(self, todo_id: int) -> Optional[Todo]:
        for todo in self._todos:
            if todo.id == todo_id:
                return todo
        return None

    def remove(self, todo_id: int) -> bool:
        todo = self.find_by_id(todo_id)
        if todo:
            self._todos.remove(todo)
            return True
        return False

class TodoFactory:
    @staticmethod
    def create(todo_id: int, title: str, description: str) -> Todo:
        return Todo(id=todo_id, title=title, description=description)

class TodoService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def create_todo(self, todo_id: int, title: str, description: str) -> Todo:
        todo = TodoFactory.create(todo_id, title, description)
        self.repository.add(todo)
        return todo

    def list_todos(self) -> List[Todo]:
        return self.repository.get_all()

    def delete_todo_by_id(self, todo_id: int) -> bool:
        return self.repository.remove(todo_id)