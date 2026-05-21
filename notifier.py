import datetime
import logging
import sys

class Notifier:
    """
    A class responsible for sending real-time notifications when content matches are detected.
    It supports printing notifications to the console and/or logging them to a dedicated event file.
    """

    def __init__(self, enable_console_output: bool = True, event_log_file: str = None):
        """
        Initializes the Notifier.

        Args:
            enable_console_output: If True, notifications will be printed to standard output (console).
            event_log_file: Path to a file where event notifications should be logged.
                            If None, file logging is disabled.
        """
        self.enable_console_output = enable_console_output
        self.event_log_file = event_log_file

        self._file_logger = None
        if self.event_log_file:
            self._setup_file_logger()

    def _setup_file_logger(self):
        """
        Sets up the file logger for event notifications.
        """
        try:
            # Use a specific logger name to avoid interfering with other loggers
            self._file_logger = logging.getLogger('content_sentinel_events')
            self._file_logger.setLevel(logging.INFO)
            self._file_logger.propagate = False  # Prevent messages from propagating to the root logger

            # Ensure handlers are added only once
            if not self._file_logger.handlers:
                file_handler = logging.FileHandler(self.event_log_file, mode='a', encoding='utf-8')
                formatter = logging.Formatter('%(asctime)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
                file_handler.setFormatter(formatter)
                self._file_logger.addHandler(file_handler)
                # Ensure the file is flushed regularly if not buffering
                # file_handler.setFormatter(logging.Formatter('%(asctime)s - %(message)s', datefmt='%Y-%m-%d %H:%M:%S'))

        except Exception as e:
            sys.stderr.write(
                f"Content Sentinel Warning: Could not set up event log file '{self.event_log_file}': {e}\n"
            )
            self._file_logger = None  # Disable file logging if setup fails

    def _format_message(self,
                        file_path: str,
                        matched_pattern: str,
                        line_content: str = None,
                        line_number: int = None,
                        timestamp: datetime.datetime = None) -> str:
        """
        Formats the notification message for output.
        """
        if timestamp is None:
            timestamp = datetime.datetime.now()

        # Format timestamp for consistency, even if not using logging's asctime
        formatted_timestamp = timestamp.strftime('%Y-%m-%d %H:%M:%S')

        message_parts = [
            f"[{formatted_timestamp}] MATCH DETECTED:",
            f"File: '{file_path}'",
            f"Pattern: '{matched_pattern}'"
        ]

        if line_number is not None:
            message_parts.append(f"Line: {line_number}")
        if line_content:
            # Truncate long lines for better readability in console/log, but keep context
            display_content = line_content.strip()
            max_display_length = 200  # Arbitrary limit for display
            if len(display_content) > max_display_length:
                display_content = display_content[:max_display_length] + "..."
            message_parts.append(f"Content: '{display_content}'")
        
        return " | ".join(message_parts)

    def notify(self,
               file_path: str,
               matched_pattern: str,
               line_content: str = None,
               line_number: int = None,
               timestamp: datetime.datetime = None):
        """
        Triggers a real-time notification based on the configured output methods.

        Args:
            file_path: The full path to the file where the match was found.
            matched_pattern: The keyword or regular expression that was matched.
            line_content: (Optional) The full line of text where the match occurred.
            line_number: (Optional) The 1-based line number within the file where the match occurred.
            timestamp: (Optional) The exact time the match was detected. Defaults to the current time.
        """
        # Ensure timestamp is a datetime object
        if not isinstance(timestamp, datetime.datetime) and timestamp is not None:
            sys.stderr.write(
                f"Content Sentinel Warning: Invalid timestamp type '{type(timestamp)}'. "
                f"Using current time for notification.\n"
            )
            timestamp = None # Let _format_message handle default

        formatted_message = self._format_message(
            file_path=file_path,
            matched_pattern=matched_pattern,
            line_content=line_content,
            line_number=line_number,
            timestamp=timestamp
        )

        if self.enable_console_output:
            print(formatted_message)

        if self._file_logger:
            try:
                self._file_logger.info(formatted_message)
            except Exception as e:
                # If logging fails during operation, report to stderr and keep going
                sys.stderr.write(
                    f"Content Sentinel Error: Failed to write to event log file '{self.event_log_file}': {e}\n"
                )

# This module does not include an `if __name__ == "__main__":` block as per the request
# for raw python code without markdown tags or example usage.