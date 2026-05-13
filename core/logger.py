import json
from datetime import datetime

def log_session(stats):
    """Saves the performance report to a JSON file for P99 analysis."""
    log_entry = {
        "timestamp": datetime.now().isoformat(),
        "stats": stats
    }
    with open("reports/session_history.json", "a") as f:
        f.write(json.dumps(log_entry) + "\n")