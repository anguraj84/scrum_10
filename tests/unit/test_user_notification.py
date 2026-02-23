import unittest
from unittest.mock import MagicMock, patch
from src.features.user_notification import UserNotification, NotificationFactory

class TestUserNotification(unittest.TestCase):

    def setUp(self):
        self.notification_factory = NotificationFactory()
        self.user_notification = UserNotification(self.notification_factory)

    def test_send_email_notification(self):
        with patch('src.features.user_notification.EmailService') as MockEmailService:
            mock_email_service = MockEmailService.return_value
            mock_email_service.send.return_value = True

            result = self.user_notification.send_notification('email', 'test@example.com', 'Test Subject', 'Test Message')

            mock_email_service.send.assert_called_once_with('test@example.com', 'Test Subject', 'Test Message')
            self.assertTrue(result)

    def test_send_sms_notification(self):
        with patch('src.features.user_notification.SMSService') as MockSMSService:
            mock_sms_service = MockSMSService.return_value
            mock_sms_service.send.return_value = True

            result = self.user_notification.send_notification('sms', '1234567890', 'Test Message')

            mock_sms_service.send.assert_called_once_with('1234567890', 'Test Message')
            self.assertTrue(result)

    def test_invalid_notification_type(self):
        with self.assertRaises(ValueError) as context:
            self.user_notification.send_notification('invalid', 'test@example.com', 'Test Subject', 'Test Message')

        self.assertEqual(str(context.exception), 'Invalid notification type')

if __name__ == '__main__':
    unittest.main()