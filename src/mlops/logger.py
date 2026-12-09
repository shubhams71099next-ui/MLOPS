import os
import sys
import logging
from datetime import datetime

log_file = f"{datetime.now().strftime('%Y-%m-%d_%H-%M-%S')}.log"
log_dir = os.path.join(os.getcwd(), "logs")
os.makedirs(log_dir, exist_ok=True)


log_file_path = os.path.join(log_dir, log_file)



logging.basicConfig(
    
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(module)s - %(message)s',
    handlers=[logging.FileHandler(os.path.join(log_file_path)), logging.StreamHandler(sys.stdout)]
    )
 
if __name__ == "__main__": 
    logging.info("Logging has started.")
    