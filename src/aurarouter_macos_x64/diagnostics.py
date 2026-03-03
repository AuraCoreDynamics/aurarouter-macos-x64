import subprocess
import platform
from .logging import get_logger

logger = get_logger(\"diagnostics\")

def run_diagnostic():
    \"\"\"Check MacOS hardware capabilities.\"\"\"
    logger.info(\"Starting MacOS diagnostics...\")
    results = {
        \"chip\": platform.processor(),
        \"is_apple_silicon\": False
    }
    
    if \"arm\" in results[\"chip\"].lower() or \"apple\" in results[\"chip\"].lower():
        results[\"is_apple_silicon\"] = True
        logger.info(\"Apple Silicon detected (M-series).\")
    else:
        logger.info(\"Intel-based Mac detected.\")
        
    return results
