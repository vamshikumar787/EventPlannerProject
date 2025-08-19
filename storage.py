# storage.py
import json
import os
from events import (
    Event, BirthdayParty, Conference, Marriage, HouseWarming,
    RingCeremony, BabyShower, Farewell, SportsMeet, MusicConcert,
    Workshop, Graduation
)

FILE = "events.json"

# Helper to reconstruct the right class
CLASS_MAP = {
    "Event": Event,
    "BirthdayParty": BirthdayParty,
    "Conference": Conference,
    "Marriage": Marriage,
    "HouseWarming": HouseWarming,
    "RingCeremony": RingCeremony,
    "BabyShower": BabyShower,
    "Farewell": Farewell,
    "SportsMeet": SportsMeet,
    "MusicConcert": MusicConcert,
    "Workshop": Workshop,
    "Graduation": Graduation,
}

def save_events(events):
    """Save events to JSON file."""
    data = []
    for e in events:
        data.append({
            "id": e.id,
            "name": e.name,
            "date": e.date,
            "participants": e.participants,
            "type": e.__class__.__name__
        })
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def load_events():
    """Load events from JSON file and reconstruct objects."""
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        data = json.load(f)
    events = []
    for item in data:
        cls = CLASS_MAP.get(item.get("type"), Event)
        obj = cls(item["name"], item["date"], item["participants"])
        obj.id = item["id"]  # preserve original ID
        events.append(obj)
    return events
