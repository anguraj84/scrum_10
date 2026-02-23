from src.models.todo import Todo
from src.api.todo import TodoRepository

class MockFeatureFactory:
    @staticmethod
    def create_todo_item(title: str, description: str) -> Todo:
        return Todo(
            title=title,
            description=description,
            completed=False
        )

class MockFeatureService:
    def __init__(self, repository: TodoRepository):
        self.repository = repository

    def add_todo_item(self, title: str, description: str) -> Todo:
        todo_item = MockFeatureFactory.create_todo_item(title, description)
        self.repository.add(todo_item)
        return todo_item

    def get_all_todo_items(self):
        return self.repository.get_all()

    def complete_todo_item(self, todo_id: int) -> bool:
        todo_item = self.repository.get_by_id(todo_id)
        if todo_item:
            todo_item.completed = True
            self.repository.update(todo_item)
            return True
        return False