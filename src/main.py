from src.routes import initialize_routes
from src.features.user_notifications import UserNotificationFactory, NotificationObserver

def main():
    # Initialize routes
    initialize_routes()
    
    # Initialize user notifications
    notification_factory = UserNotificationFactory()
    notification_observer = NotificationObserver()
    
    # Example usage of the notification system
    notification = notification_factory.create_notification("Welcome", "Welcome to our service!")
    notification_observer.attach(notification)
    notification_observer.notify_all()

if __name__ == "__main__":
    main()