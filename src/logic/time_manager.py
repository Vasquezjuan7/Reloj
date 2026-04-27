import datetime

class TimeManager:
    @staticmethod
    def get_current_time():
        """Returns the current system time."""
        return datetime.datetime.now()

    @staticmethod
    def format_time(dt):
        """Formats a datetime object to HH:MM:SS string."""
        return dt.strftime("%H:%M:%S")
