import logging
import os
import sys

APP_ENV = os.getenv('APP_ENV', 'PROD')

handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.DEBUG if APP_ENV == 'DEV' else logging.INFO)
formatter = logging.Formatter('%(levelname)s - %(asctime)s - %(message)s')
handler.setFormatter(formatter)

root_logger = logging.getLogger()
root_logger.setLevel(logging.DEBUG)
root_logger.handlers = []
root_logger.addHandler(handler)

logger = logging.getLogger('reply_bot')
