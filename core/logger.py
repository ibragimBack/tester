import logging
import datetime
from typing import Dict, Any

from pythonjsonlogger import jsonlogger

from core.config import settings

logger = logging.getLogger()

log_Handler = logging.StreamHandler()


class CustomJsonFormatter(jsonlogger.JsonFormatter):
    def add_fields(
            self, log_record: Dict[str, Any], record: logging.LogRecord,
            message_dict: Dict[str, Any]
    ) -> None:
        super(CustomJsonFormatter, self).add_fields(
            log_record, record, message_dict
        )
        if not log_record.get("timestamp"):
            now = datetime.datetime.now(datetime.UTC).strftime(
                "%Y-%m-%dT%H:%M:%S.%fZ")
            log_record["timestamp"] = now
        if log_record.get("level"):
            log_record["level"] = log_record["level"].upper()
        else:
            log_record["level"] = record.levelname


formatter = CustomJsonFormatter(
    "%(timestamp)s %(level)s %(message)s %(module)s %(funcName)s"
)

log_Handler.setFormatter(formatter)
logger.addHandler(log_Handler)
logger.setLevel(settings.LOG_LEVEL)
