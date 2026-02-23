# src/features/user_notification.py

from abc import ABC, abstractmethod
from typing import List, Dict

class Observer(ABC):
    @abstractmethod
    def update(self, message: str) -> None:
        pass

class Subject(ABC):
    def __init__(self):
        self._observers: List[Observer] = []

    def attach(self, observer: Observer) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: Observer) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, message: str) -> None:
        for observer in self._observers:
            observer.update(message)

class UserNotification(Subject):
    def __init__(self):
        super().__init__()

    def create_notification(self, message: str) -> None:
        # Logic to create a notification
        self.notify(message)

class EmailNotification(Observer):
    def update(self, message: str) -> None:
        # Logic to send an email notification
        print(f"Email Notification: {message}")

class SMSNotification(Observer):
    def update(self, message: str) -> None:
        # Logic to send an SMS notification
        print(f"SMS Notification: {message}")

class NotificationFactory:
    @staticmethod
    def create_notification(notification_type: str) -> Observer:
        if notification_type == "email":
            return EmailNotification()
        elif notification_type == "sms":
            return SMSNotification()
        else:
            raise ValueError(f"Unknown notification type: {notification_type}")

# Example usage
if __name__ == "__main__":
    user_notification = UserNotification()
    email_observer = NotificationFactory.create_notification("email")
    sms_observer = NotificationFactory.create_notification("sms")

    user_notification.attach(email_observer)
    user_notification.attach(sms_observer)

    user_notification.create_notification("This is a test notification.")