import unittest
from unittest.mock import MagicMock, patch
from src.features.user_notifications import UserNotificationManager, NotificationObserver

class TestUserNotifications(unittest.TestCase):

    def setUp(self):
        self.notification_manager = UserNotificationManager()
        self.mock_observer = MagicMock(spec=NotificationObserver)
        self.notification_manager.register_observer(self.mock_observer)

    def test_register_observer(self):
        new_observer = MagicMock(spec=NotificationObserver)
        self.notification_manager.register_observer(new_observer)
        self.assertIn(new_observer, self.notification_manager._observers)

    def test_unregister_observer(self):
        self.notification_manager.unregister_observer(self.mock_observer)
        self.assertNotIn(self.mock_observer, self.notification_manager._observers)

    def test_notify_observers(self):
        message = "New notification"
        self.notification_manager.notify_observers(message)
        self.mock_observer.update.assert_called_once_with(message)

    @patch('src.features.user_notifications.NotificationFactory')
    def test_create_notification(self, MockNotificationFactory):
        mock_notification = MockNotificationFactory.create.return_value
        message = "Test notification"
        notification = self.notification_manager.create_notification(message)
        MockNotificationFactory.create.assert_called_once_with(message)
        self.assertEqual(notification, mock_notification)

    def test_observer_update_called_with_correct_message(self):
        message = "Another notification"
        self.notification_manager.notify_observers(message)
        self.mock_observer.update.assert_called_with(message)

    def test_no_observers_no_notification(self):
        self.notification_manager.unregister_observer(self.mock_observer)
        message = "No observers"
        self.notification_manager.notify_observers(message)
        self.mock_observer.update.assert_not_called()

if __name__ == '__main__':
    unittest.main()