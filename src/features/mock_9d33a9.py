# src/features/mock_9d33a9.py

from src.models.todo import Todo
from src.config.settings import get_database_session

class TodoRepository:
    def __init__(self, session_factory=get_database_session):
        self.session_factory = session_factory

    def get_todo_by_id(self, todo_id):
        session = self.session_factory()
        try:
            todo = session.query(Todo).filter(Todo.id == todo_id).one_or_none()
            return todo
        finally:
            session.close()

    def create_todo(self, title, description):
        session = self.session_factory()
        try:
            new_todo = Todo(
                title=title,
                description=description
            )
            session.add(new_todo)
            session.commit()
            return new_todo
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

class TodoFactory:
    @staticmethod
    def create_todo_instance(title, description):
        return Todo(
            title=title,
            description=description
        )