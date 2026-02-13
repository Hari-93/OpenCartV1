import logging
import os

class LogGen:
    @staticmethod
    def loggen():
        # Create logs directory if not exists
        log_dir = os.path.join(os.getcwd(), "logs")
        os.makedirs(log_dir, exist_ok=True)

        log_file = os.path.join(log_dir, "automation.log")

        logger = logging.getLogger("automationLogger")
        logger.setLevel(logging.DEBUG)

        # Prevent duplicate logs
        if not logger.handlers:
            file_handler = logging.FileHandler(log_file)
            formatter = logging.Formatter(
                "%(asctime)s - %(levelname)s - %(message)s",
                datefmt="%m/%d/%Y %H:%M:%S"
            )
            file_handler.setFormatter(formatter)
            logger.addHandler(file_handler)

        return logger