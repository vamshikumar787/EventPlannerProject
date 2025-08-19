# events.py
from typing import List
import uuid

def _unique_preserve_order(items: List[str]) -> List[str]:
    seen = set()
    out = []
    for i in items:
        if i and i not in seen:
            seen.add(i)
            out.append(i)
    return out

class Event:
    def __init__(self, name: str, date: str, participants: List[str]):
        self.id = str(uuid.uuid4())[:8]  # short id
        self.name = name.strip()
        self.date = date.strip()
        self._participants = _unique_preserve_order([p.strip() for p in participants if p.strip()])

    @property
    def participants(self) -> List[str]:
        return list(self._participants)

    def add_participant(self, participant: str):
        p = participant.strip()
        if p and p not in self._participants:
            self._participants.append(p)

    def remove_participant(self, participant: str):
        p = participant.strip()
        if p in self._participants:
            self._participants.remove(p)

    def show_summary(self):
        print("\n🎉 Event Created Successfully! 🎉")
        print(f"ID: {self.id}")
        print(f"Event Name: {self.name}")
        print(f"Date: {self.date}")
        print(f"Participants ({len(self._participants)}): {', '.join(self._participants)}")

    def extra_info(self):
        pass

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "type": self.__class__.__name__,
            "name": self.name,
            "date": self.date,
            "participants": self._participants
        }

    @classmethod
    def from_dict(cls, d: dict):
        mapping = {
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
        K = mapping.get(d.get("type", "Event"), Event)
        obj = K(d.get("name", ""), d.get("date", ""), d.get("participants", []))
        obj.id = d.get("id", obj.id)
        return obj

# ---------- Subclasses ----------
class BirthdayParty(Event):
    def extra_info(self):
        print("🎂 Birthday Party: cake & decorations will be arranged.")

class Conference(Event):
    def extra_info(self):
        print("📢 Conference: guest speakers and sessions will be scheduled.")

class Marriage(Event):
    def extra_info(self):
        print("💍 Marriage: ceremony, rituals and reception will be planned.")

class HouseWarming(Event):
    def extra_info(self):
        print("🏡 House Warming: blessings and house rituals will be prepared.")

class RingCeremony(Event):
    def extra_info(self):
        print("💎 Ring Ceremony: rings will be exchanged and photographed.")

class BabyShower(Event):
    def extra_info(self):
        print("👶 Baby Shower: gifts and blessings for the expecting parents.")

class Farewell(Event):
    def extra_info(self):
        print("👋 Farewell Party: speeches and memory sharing will take place.")

class SportsMeet(Event):
    def extra_info(self):
        print("🏆 Sports Meet: teams will compete in organized events.")

class MusicConcert(Event):
    def extra_info(self):
        print("🎶 Music Concert: live performances by artists.")

class Workshop(Event):
    def extra_info(self):
        print("🎓 Workshop: hands-on learning sessions will be conducted.")

class Graduation(Event):
    def extra_info(self):
        print("🎓 Graduation: degrees/certificates will be awarded.")
