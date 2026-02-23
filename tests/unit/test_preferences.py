import unittest
from src.notifications.preferences import UserNotificationPreferences

class TestUserNotificationPreferences(unittest.TestCase):

    def setUp(self):
        self.preferences = UserNotificationPreferences()

    def test_initial_preferences(self):
        self.assertFalse(self.preferences.email_notifications)
        self.assertFalse(self.preferences.sms_notifications)
        self.assertFalse(self.preferences.push_notifications)

    def test_enable_email_notifications(self):
        self.preferences.enable_email_notifications()
        self.assertTrue(self.preferences.email_notifications)

    def test_disable_email_notifications(self):
        self.preferences.enable_email_notifications()
        self.preferences.disable_email_notifications()
        self.assertFalse(self.preferences.email_notifications)

    def test_enable_sms_notifications(self):
        self.preferences.enable_sms_notifications()
        self.assertTrue(self.preferences.sms_notifications)

    def test_disable_sms_notifications(self):
        self.preferences.enable_sms_notifications()
        self.preferences.disable_sms_notifications()
        self.assertFalse(self.preferences.sms_notifications)

    def test_enable_push_notifications(self):
        self.preferences.enable_push_notifications()
        self.assertTrue(self.preferences.push_notifications)

    def test_disable_push_notifications(self):
        self.preferences.enable_push_notifications()
        self.preferences.disable_push_notifications()
        self.assertFalse(self.preferences.push_notifications)

    def test_set_all_notifications(self):
        self.preferences.set_all_notifications(True)
        self.assertTrue(self.preferences.email_notifications)
        self.assertTrue(self.preferences.sms_notifications)
        self.assertTrue(self.preferences.push_notifications)

        self.preferences.set_all_notifications(False)
        self.assertFalse(self.preferences.email_notifications)
        self.assertFalse(self.preferences.sms_notifications)
        self.assertFalse(self.preferences.push_notifications)

if __name__ == '__main__':
    unittest.main()