class NotificationService:
    def __init__(self, notifier):
        self.notifier = notifier

    def send_confirmation(self, to, slot):
        self.notifier.send(to, f"Your appointment is confirmed for {slot}.")

    def send_cancellation(self, to, slot):
        self.notifier.send(to, f"Your appointment on {slot} has been cancelled.")