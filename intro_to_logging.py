import logging

logging.basicConfig(level=logging.DEBUG, format="%(levelname)s: %(message)s")

logging.debug("hidden at INFO level")
logging.info("book borrowed")
logging.warning("book not found")