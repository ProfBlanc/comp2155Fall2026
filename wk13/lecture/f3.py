"""
Logging:
    the process of recording events of what is executing in the app
"""
import logging

logging.basicConfig(level=logging.DEBUG,
                    format='%(asctime)s - %(levelname)s - %(message)s',
                    filename="logfile.log", filemode="a")

logging.debug("Logging debug message")
logging.info("Logging info message")
logging.critical("Logging critical message")
logging.error("Logging error message")
logging.warning("Logging warning message")


"""
Step 1
Connect to router
logging.info("Successfully connected to router"

Step 2


Step 3

Failure
    Timeouts
    logging.error("Connection timed out")

"""