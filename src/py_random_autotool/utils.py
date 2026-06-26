"""Utility functions - randomly generated."""

import json
import random
import time
from pathlib import Path
from typing import List, Dict

def load_config(path: str) -> dict:
    """Load JSON config."""
    p = Path(path)
    if p.exists():
        return json.loads(p.read_text(encoding="utf-8"))
    return {"name": "default-random-tool", "version": "1.0.0"}

def run_random_tasks(count: int) -> List[Dict]:
    """Simulate running random automation tasks."""
    tasks = []
    for i in range(count):
        task = {
            "id": i + 1,
            "type": random.choice(["http", "parse", "scrape", "notify"]),
            "duration": round(random.uniform(0.2, 2.8), 2),
            "status": "success",
            "timestamp": time.time()
        }
        tasks.append(task)
        time.sleep(0.05)  # fake work
    return tasks

def generate_random_string(length: int = 12) -> str:
    """Helper for random data."""
    chars = "abcdefghijklmnopqrstuvwxyz0123456789"
    return "".join(random.choice(chars) for _ in range(length))
