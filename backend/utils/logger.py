import logging
from logging.handlers import RotatingFileHandler
import os
from backend.config.settings import settings


def setup_logger(name: str, log_file: str = None, level: int = None) -> logging.Logger:
    """
    Set up a logger with specified name and configuration.
    
    Args:
        name: Name of the logger
        log_file: Optional file path for file logging
        level: Logging level (defaults to DEBUG if debug_mode is True, otherwise INFO)
    
    Returns:
        Configured logger instance
    """
    # Create logger
    logger = logging.getLogger(name)
    
    # Set logging level based on settings
    if level is None:
        level = logging.DEBUG if settings.debug_mode else logging.INFO
    logger.setLevel(level)
    
    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger
    
    # Create formatters
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        # Ensure log directory exists
        log_dir = os.path.dirname(log_file)
        if log_dir and not os.path.exists(log_dir):
            os.makedirs(log_dir)
        
        file_handler = RotatingFileHandler(
            log_file, maxBytes=10*1024*1024, backupCount=5  # 10MB max, 5 backups
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)
    
    return logger


# Create a general logger for the application
app_logger = setup_logger("rag_chatbot", "logs/app.log")