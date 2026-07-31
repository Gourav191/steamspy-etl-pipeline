import logging
from datetime import datetime
from config import LOGS_FOLDER

def setup_logger():
    
    logger=logging.getLogger("ETL")
    if logger.handlers:
        logger.handlers.clear()
    logger.setLevel(logging.INFO)
    
    name=datetime.now().strftime("%y%m%d_%H%M%S")
    
    log_file=f"{LOGS_FOLDER}/{name}etl.log"
    formatter=logging.Formatter("%(asctime)s | %(levelname)s | %(message)s")
    
    file_handler=logging.FileHandler(log_file)
    stream_handler=logging.StreamHandler()
    
    file_handler.setFormatter(formatter)
    stream_handler.setFormatter(formatter)
    
    logger.addHandler(file_handler)
    logger.addHandler(stream_handler)
    
    return logger