import os
import time
import logging
from ..core.config import settings

logger = logging.getLogger(__name__)

def cleanup_temp_files():
    """
    Temp klasöründeki süresi dolmuş dosyaları siler.
    """
    current_time = time.time()
    temp_dir = settings.TEMP_DIR

    if not os.path.exists(temp_dir):
        return

    for filename in os.listdir(temp_dir):
        file_path = os.path.join(temp_dir, filename)
        try:
            if os.path.isfile(file_path):
                file_age = current_time - os.path.getmtime(file_path)
                if file_age > settings.CLEANUP_INTERVAL:
                    os.remove(file_path)
                    logger.info(f"Deleted old file: {filename}")
        except Exception as e:
            logger.error(f"Error deleting file {filename}: {e}")
