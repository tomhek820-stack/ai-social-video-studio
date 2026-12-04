"""Local rotating logs for diagnostics; no network telemetry or secrets."""
import logging
import os
from logging.handlers import RotatingFileHandler

def configure_logging(root,name="studio"):
    folder=os.path.join(root,"logs")
    os.makedirs(folder,exist_ok=True)
    logger=logging.getLogger(name)
    logger.setLevel(logging.INFO)
    logger.propagate=False
    path=os.path.join(folder,"studio.log")
    if not any(getattr(handler,"baseFilename",None)==os.path.abspath(path) for handler in logger.handlers):
        handler=RotatingFileHandler(path,maxBytes=2*1024*1024,backupCount=3,encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s"))
        logger.addHandler(handler)
    return logger
