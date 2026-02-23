# src/features/user_notifications.py

from abc import ABC, abstractmethod
from typing import List, Dict, Any

# Observer pattern interfaces
class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass

class Subject(ABC):
    @abstractmethod
    def attach(self, observer: Observer) -> None:
        pass

    @abstractmethod
    def detach(self, observer: Observer) -> None:
        pass

    @abstractmethod
    def notify(self) -> None:
        pass

# Concrete observer
class UserNotificationObserver(Observer):
    def __init__(self, user_id: int):
        self.user_id = user_id

    def update(self, message: str) -> None:
        # Logic to send notification to the user
        print(f"Notification to user {self.user_id}: {message}")

# Concrete subject
class NotificationService(Subject):
    def __init__(self):
        self._observers: List[Observer] = []
        self._state: Dict[str, Any] = {}

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self) -> None:
        for observer in self._observers:
            observer.update(self._state.get('message', ''))

    def create_notification(self, message: str) -> None:
        self._state['message'] = message
        self.notify()

# Factory pattern for creating notifications
class UserNotificationFactory:
    @staticmethod
    def create_user_notification(user_id: int) -> UserNotificationObserver:
        return UserNotificationObserver(user_id)

# Example usage
if __name__ == "__main__":
    notification_service = NotificationService()

    user1 = UserNotificationFactory.create_user_notification(1)
    user2 = UserNotificationFactory.create_user_notification(2)

    notification_service.attach(user1)
    notification_service.attach(user2)

    notification_service.create_notification("This is a test notification.")