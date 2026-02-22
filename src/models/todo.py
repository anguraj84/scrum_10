from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class TodoTask(Base):
    __tablename__ = 'todo_tasks'

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1024), nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String(50), default='medium')

    def __init__(self, title, description=None, completed=False, priority='medium'):
        self.title = title
        self.description = description
        self.completed = completed
        self.priority = priority

    def __repr__(self):
        return f"<TodoTask(id={self.id}, title={self.title}, completed={self.completed}, priority={self.priority})>"