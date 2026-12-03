"""Tiny progress store. progress.json lives in the repo root and is git-ignored."""
import json, os, time

PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "progress.json")


def load():
    if os.path.exists(PATH):
        try:
            with open(PATH) as f:
                return json.load(f)
        except Exception:
            pass
    return {}


def save(data):
    with open(PATH, "w") as f:
        json.dump(data, f, indent=2)


def set_status(topic, status, **extra):
    data = load()
    entry = data.get(topic, {})
    entry.update(status=status, at=time.strftime("%Y-%m-%d %H:%M"), **extra)
    data[topic] = entry
    save(data)


def bump_attempts(topic):
    data = load()
    entry = data.setdefault(topic, {})
    entry["attempts"] = entry.get("attempts", 0) + 1
    save(data)


def status_of(topic):
    return load().get(topic, {}).get("status", "todo")
