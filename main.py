# main.py
from events import (
    Event, BirthdayParty, Conference, Marriage, HouseWarming,
    RingCeremony, BabyShower, Farewell, SportsMeet, MusicConcert,
    Workshop, Graduation
)
from storage import save_events, load_events
from utils import validate_date, sanitize_participants

def choose_event_class(choice: str):
    mapping = {
        "1": BirthdayParty,
        "2": Conference,
        "3": Marriage,
        "4": HouseWarming,
        "5": RingCeremony,
        "6": BabyShower,
        "7": Farewell,
        "8": SportsMeet,
        "9": MusicConcert,
        "10": Workshop,
        "11": Graduation,
    }
    return mapping.get(choice, Event)

def add_event(events):
    name = input("Enter Event Name: ").strip()
    date = input("Enter Event Date (DD/MM/YYYY): ").strip()
    if not validate_date(date):
        print("⚠️ Invalid date format. Use DD/MM/YYYY.")
        return
    raw = input("Enter Participants (comma separated): ")
    participants = sanitize_participants(raw)
    if not participants:
        print("⚠️ Participant list cannot be empty.")
        return

    print("\nSelect Event Type:")
    print("1. Birthday Party\n2. Conference\n3. Marriage\n4. House Warming\n5. Ring Ceremony")
    print("6. Baby Shower\n7. Farewell\n8. Sports Meet\n9. Music Concert\n10. Workshop\n11. Graduation")
    choice = input("Enter choice (1-11, any other for General): ").strip()

    klass = choose_event_class(choice)
    event = klass(name, date, participants)
    events.append(event)
    save_events(events)
    event.show_summary()
    event.extra_info()

def list_events(events):
    if not events:
        print("\nNo events stored yet.")
        return
    print("\nSaved Events:")
    for e in events:
        print(f"- ID: {e.id} | {e.name} | {e.date} | Participants: {len(e.participants)}")

def view_event(events):
    eid = input("Enter event ID to view details: ").strip()
    for e in events:
        if e.id == eid:
            e.show_summary()
            e.extra_info()
            return
    print("⚠️ Event ID not found.")

def delete_event(events):
    eid = input("Enter event ID to delete: ").strip()
    for i, e in enumerate(events):
        if e.id == eid:
            confirm = input(f"Delete event '{e.name}' (Y/N)? ").strip().lower()
            if confirm == "y":
                events.pop(i)
                save_events(events)
                print("✅ Event deleted.")
            else:
                print("Cancelled.")
            return
    print("⚠️ Event ID not found.")

def all_participants(events):
    seen = []
    for e in events:
        for p in e.participants:
            if p not in seen:
                seen.append(p)
    if not seen:
        print("No participants found.")
    else:
        print("\nAll participants across events:")
        for i, p in enumerate(seen, 1):
            print(f"{i}. {p}")

def main():
    events = load_events()
    print("📘 Welcome to Event Planner System 📘")
    while True:
        print("\nMenu:")
        print("1. Add New Event")
        print("2. List All Events (summary)")
        print("3. View Event Details by ID")
        print("4. Delete Event by ID")
        print("5. View All Participants")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            add_event(events)
        elif choice == "2":
            list_events(events)
        elif choice == "3":
            view_event(events)
        elif choice == "4":
            delete_event(events)
        elif choice == "5":
            all_participants(events)
        elif choice == "6":
            print("👋 Exiting. Goodbye!")
            break
        else:
            print("⚠️ Invalid choice. Try again.")

if __name__ == "__main__":
    main()
