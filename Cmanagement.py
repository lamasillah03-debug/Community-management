import datetime
import json
import os

class Member:
    def __init__(self, member_id, name, email, phone, join_date=None):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.phone = phone
        self.join_date = join_date or datetime.date.today()
        self.events_registered = []

    def to_dict(self):
        return {
            'member_id': self.member_id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'join_date': str(self.join_date),
            'events_registered': self.events_registered
        }

    @classmethod
    def from_dict(cls, data):
        member = cls(data['member_id'], data['name'], data['email'], data['phone'], datetime.date.fromisoformat(data['join_date']))
        member.events_registered = data['events_registered']
        return member

    def __str__(self):
        return f"ID: {self.member_id}, Name: {self.name}, Email: {self.email}, Phone: {self.phone}, Joined: {self.join_date}"

class Event:
    def __init__(self, event_id, title, description, date, time, location, capacity):
        self.event_id = event_id
        self.title = title
        self.description = description
        self.date = date
        self.time = time
        self.location = location
        self.capacity = capacity
        self.attendees = []

    def to_dict(self):
        return {
            'event_id': self.event_id,
            'title': self.title,
            'description': self.description,
            'date': str(self.date),
            'time': self.time,
            'location': self.location,
            'capacity': self.capacity,
            'attendees': self.attendees
        }

    @classmethod
    def from_dict(cls, data):
        event = cls(data['event_id'], data['title'], data['description'], datetime.date.fromisoformat(data['date']), data['time'], data['location'], data['capacity'])
        event.attendees = data['attendees']
        return event

    def register_member(self, member_id):
        if len(self.attendees) < self.capacity and member_id not in self.attendees:
            self.attendees.append(member_id)
            return True
        return False

    def unregister_member(self, member_id):
        if member_id in self.attendees:
            self.attendees.remove(member_id)
            return True
        return False

    def __str__(self):
        return f"ID: {self.event_id}, Title: {self.title}, Date: {self.date}, Time: {self.time}, Location: {self.location}, Capacity: {self.capacity}, Attendees: {len(self.attendees)}"

class Announcement:
    def __init__(self, ann_id, title, content, date=None):
        self.ann_id = ann_id
        self.title = title
        self.content = content
        self.date = date or datetime.date.today()

    def to_dict(self):``
        return {
            'ann_id': self.ann_id,
            'title': self.title,
            'content': self.content,
            'date': str(self.date)
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data['ann_id'], data['title'], data['content'], datetime.date.fromisoformat(data['date']))

    def __str__(self):
        return f"ID: {self.ann_id}, Title: {self.title}, Date: {self.date}\nContent: {self.content}"

class CommunityManagementSystem:
    def __init__(self, data_file='community_data.json'):
        self.data_file = data_file
        self.members = {}
        self.events = {}
        self.announcements = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, 'r') as f:
                data = json.load(f)
                self.members = {mid: Member.from_dict(m) for mid, m in data.get('members', {}).items()}
                self.events = {eid: Event.from_dict(e) for eid, e in data.get('events', {}).items()}
                self.announcements = {aid: Announcement.from_dict(a) for aid, a in data.get('announcements', {}).items()}

    def save_data(self):
        data = {
            'members': {mid: m.to_dict() for mid, m in self.members.items()},
            'events': {eid: e.to_dict() for eid, e in self.events.items()},
            'announcements': {aid: a.to_dict() for aid, a in self.announcements.items()}
        }
        with open(self.data_file, 'w') as f:
            json.dump(data, f, indent=4)

    def add_member(self, name, email, phone):
        member_id = str(len(self.members) + 1)
        member = Member(member_id, name, email, phone)
        self.members[member_id] = member
        self.save_data()
        return member_id

    def remove_member(self, member_id):
        if member_id in self.members:
            # Remove from events
            for event in self.events.values():
                event.unregister_member(member_id)
            del self.members[member_id]
            self.save_data()
            return True
        return False

    def update_member(self, member_id, name=None, email=None, phone=None):
        if member_id in self.members:
            member = self.members[member_id]
            if name: member.name = name
            if email: member.email = email
            if phone: member.phone = phone
            self.save_data()
            return True
        return False

    def get_member(self, member_id):
        return self.members.get(member_id)

    def list_members(self):
        return list(self.members.values())

    def create_event(self, title, description, date, time, location, capacity):
        event_id = str(len(self.events) + 1)
        event = Event(event_id, title, description, date, time, location, capacity)
        self.events[event_id] = event
        self.save_data()
        return event_id

    def register_for_event(self, member_id, event_id):
        if member_id in self.members and event_id in self.events:
            member = self.members[member_id]
            event = self.events[event_id]
            if event.register_member(member_id):
                member.events_registered.append(event_id)
                self.save_data()
                return True
        return False

    def unregister_from_event(self, member_id, event_id):
        if member_id in self.members and event_id in self.events:
            member = self.members[member_id]
            event = self.events[event_id]
            if event.unregister_member(member_id):
                if event_id in member.events_registered:
                    member.events_registered.remove(event_id)
                self.save_data()
                return True
        return False

    def get_event(self, event_id):
        return self.events.get(event_id)

    def list_events(self):
        return list(self.events.values())

    def create_announcement(self, title, content):
        ann_id = str(len(self.announcements) + 1)
        announcement = Announcement(ann_id, title, content)
        self.announcements[ann_id] = announcement
        self.save_data()
        return ann_id

    def list_announcements(self):
        return list(self.announcements.values())

    def generate_report(self):
        total_members = len(self.members)
        total_events = len(self.events)
        total_announcements = len(self.announcements)
        event_attendance = sum(len(event.attendees) for event in self.events.values())
        avg_attendance = event_attendance / total_events if total_events > 0 else 0
        return {
            'Total Members': total_members,
            'Total Events': total_events,
            'Total Announcements': total_announcements,
            'Total Event Attendance': event_attendance,
            'Average Attendance per Event': avg_attendance
        }

def validate_date(date_str):
    try:
        return datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
    except ValueError:
        return None

def validate_email(email):
    return '@' in email and '.' in email

def main():
    cms = CommunityManagementSystem()

    while True:
        print("\n=== Community Management System ===")
        print("1. Add Member")
        print("2. Remove Member")
        print("3. Update Member")
        print("4. View Members")
        print("5. Create Event")
        print("6. Register for Event")
        print("7. Unregister from Event")
        print("8. View Events")
        print("9. Create Announcement")
        print("10. View Announcements")
        print("11. Generate Report")
        print("12. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == '1':
            name = input("Enter name: ").strip()
            email = input("Enter email: ").strip()
            phone = input("Enter phone: ").strip()
            if not name or not validate_email(email) or not phone:
                print("Invalid input. Please try again.")
                continue
            member_id = cms.add_member(name, email, phone)
            print(f"Member added with ID: {member_id}")

        elif choice == '2':
            member_id = input("Enter member ID: ").strip()
            if cms.remove_member(member_id):
                print("Member removed.")
            else:
                print("Member not found.")

        elif choice == '3':
            member_id = input("Enter member ID: ").strip()
            name = input("Enter new name (leave blank to skip): ").strip() or None
            email = input("Enter new email (leave blank to skip): ").strip() or None
            phone = input("Enter new phone (leave blank to skip): ").strip() or None
            if cms.update_member(member_id, name, email, phone):
                print("Member updated.")
            else:
                print("Member not found.")

        elif choice == '4':
            members = cms.list_members()
            if members:
                for member in members:
                    print(member)
            else:
                print("No members.")

        elif choice == '5':
            title = input("Enter event title: ").strip()
            description = input("Enter description: ").strip()
            date_str = input("Enter date (YYYY-MM-DD): ").strip()
            date = validate_date(date_str)
            if not date:
                print("Invalid date format.")
                continue
            time = input("Enter time (HH:MM): ").strip()
            location = input("Enter location: ").strip()
            try:
                capacity = int(input("Enter capacity: ").strip())
            except ValueError:
                print("Invalid capacity.")
                continue
            if not title or not description or not time or not location or capacity <= 0:
                print("Invalid input.")
                continue
            event_id = cms.create_event(title, description, date, time, location, capacity)
            print(f"Event created with ID: {event_id}")

        elif choice == '6':
            member_id = input("Enter member ID: ").strip()
            event_id = input("Enter event ID: ").strip()
            if cms.register_for_event(member_id, event_id):
                print("Registered successfully.")
            else:
                print("Registration failed. Check IDs or capacity.")

        elif choice == '7':
            member_id = input("Enter member ID: ").strip()
            event_id = input("Enter event ID: ").strip()
            if cms.unregister_from_event(member_id, event_id):
                print("Unregistered successfully.")
            else:
                print("Unregistration failed.")

        elif choice == '8':
            events = cms.list_events()
            if events:
                for event in events:
                    print(event)
            else:
                print("No events.")

        elif choice == '9':
            title = input("Enter announcement title: ").strip()
            content = input("Enter content: ").strip()
            if not title or not content:
                print("Invalid input.")
                continue
            ann_id = cms.create_announcement(title, content)
            print(f"Announcement created with ID: {ann_id}")

        elif choice == '10':
            announcements = cms.list_announcements()
            if announcements:
                for ann in announcements:
                    print(ann)
                    print("-" * 40)
            else:
                print("No announcements.")

        elif choice == '11':
            report = cms.generate_report()
            for key, value in report.items():
                print(f"{key}: {value}")

        elif choice == '12':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()