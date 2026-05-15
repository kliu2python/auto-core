import logging
from app.engine.soar.core.driver.base import BaseDriver
from pydantic import BaseModel

logger = logging.getLogger("CoreService")

class CoreService:
    """
    Core system services.
    """
    def __init__(self, driver: BaseDriver):
        self.driver = driver
