import os
import sys
from logger import logging

def error_message_detail(error, error_detail: sys):
    """Generate a detailed error message for the given exception.

    """
    _, _, exc_tb = error_detail.exc_info()
    file_name = os.path.split(exc_tb.tb_frame.f_code.co_filename)[1]
    error_message = f"Error occurred in script: [{file_name}] at line number: [{exc_tb.tb_lineno}] error message: [{str(error)}]"
    return error_message


class CustomException(Exception):
    """Base class for custom exceptions in the MLOps module."""
    def __init__(self, message, error_detail: sys):
        super().__init__(message)
        self.error_message = error_message_detail(message, error_detail=error_detail)

    def __str__(self):
        return self.error_message


if __name__ == "__main__":
    try:
        a = 1 / 0
    except Exception as e:
        logging.info("An error occurred")
        raise CustomException(e, sys)

