class Notifier:
    def send(self, to, message):
        raise NotImplementedError


class EmailNotifier(Notifier):
    def send(self, to, message):
        print(f"[EMAIL to {to}] {message}")


class SMSNotifier(Notifier):
    def send(self, to, message):
        print(f"[SMS to {to}] {message}")


class NotifierFactory:
    _channels = {"email": EmailNotifier, "sms": SMSNotifier}

    @staticmethod
    def create(channel):
        cls = NotifierFactory._channels.get(channel)
        if cls is None:
            raise ValueError("Unknown notification channel")
        return cls()