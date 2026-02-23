# src/notifications/preferences.py

from typing import List, Dict, Callable

class NotificationPreference:
    def __init__(self, user_id: int, preferences: Dict[str, bool]):
        self.user_id = user_id
        self.preferences = preferences

    def update_preference(self, notification_type: str, enabled: bool) -> None:
        if notification_type in self.preferences:
            self.preferences[notification_type] = enabled
        else:
            raise ValueError(f"Notification type {notification_type} not found.")

    def is_enabled(self, notification_type: str) -> bool:
        return self.preferences.get(notification_type, False)

class NotificationPreferenceFactory:
    @staticmethod
    def create(user_id: int, preferences: Dict[str, bool]) -> NotificationPreference:
        return NotificationPreference(user_id, preferences)

class NotificationObserver:
    def __init__(self):
        self._observers: List[Callable[[NotificationPreference], None]] = []

    def register(self, observer: Callable[[NotificationPreference], None]) -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def unregister(self, observer: Callable[[NotificationPreference], None]) -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, preference: NotificationPreference) -> None:
        for observer in self._observers:
            observer(preference)

# Example usage:
# preference = NotificationPreferenceFactory.create(1, {"email": True, "sms": False})
# observer = NotificationObserver()
# observer.register(lambda pref: print(f"Preferences updated for user {pref.user_id}"))
# observer.notify(preference)