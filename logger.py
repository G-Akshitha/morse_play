import logging
import os
import time

os.makedirs("logs", exist_ok=True)

logging.basicConfig(
    filename="logs/session.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)
logger = logging.getLogger(__name__)

def log_attempt(logs, target_letter, detected_letter, correct, speed):
    # Logs a single attempt made by the player.

    logs.append({
        "letter": target_letter,
        "detected": detected_letter,
        "correct": correct,
        "speed": speed,
        "timestamp": time.time()
    })