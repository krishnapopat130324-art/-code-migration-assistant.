import os
import logging
from datetime import datetime

def save_file(content, path):
    """Save content to file"""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w') as f:
        f.write(content)

def read_file(path):
    """Read file content"""
    with open(path, 'r') as f:
        return f.read()

def get_file_extension(filename):
    """Get file extension"""
    return filename.split('.')[-1] if '.' in filename else ''

def setup_logger(name):
    """Setup logger"""
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)
    
    handler = logging.StreamHandler()
    handler.setFormatter(logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    ))
    logger.addHandler(handler)
    
    return logger

def get_timestamp():
    """Get current timestamp"""
    return datetime.now().strftime("%Y%m%d_%H%M%S")