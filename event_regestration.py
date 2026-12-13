events = {
    "E101": ("Coding Challenge", 30),
    "E102": ("Robotics", 25),
    "E103": ("Technical Quiz", 40),
    "E104": ("Project Expo", 20)
}

students = {}
registrations = {
    "E101": set(),
    "E102": set(),
    "E103": set(),
    "E104": set()
}


def display_events():
    print("\nAvailable Events:")
    for eid, info in events.items():
        print(eid, info[0], "Maximum:", info[1])


def register_student():
    sid = input("Enter Student ID: ")
    name = input("Enter Student Name: ")
    eid = input("Enter Event ID: ")

    if eid not in events:
        print("Invalid Event ID")
    elif sid in registrations[eid]:
        print("Duplicate registration not allowed")
    elif len(registrations[eid]) >= events[eid][1]:
        print("Event is full")
    else:
        if sid not in students:
            students[sid] = {"name": name, "events": set()}

        students[sid]["events"].add(eid)
        registrations[eid].add(sid)

        print("Registration successful")


def search_student():
    sid = input("Enter Student ID: ")

    if sid in students:
        print("Student Name:", students[sid]["name"])
        print("Registered Events:")

        for eid in students[sid]["events"]:
            print(events[eid][0])
    else:
        print("Student not found")


def cancel_registration():
    sid = input("Enter Student ID: ")
    eid = input("Enter Event ID: ")

    if eid in events and sid in registrations[eid]:
        registrations[eid].remove(sid)
        students[sid]["events"].remove(eid)

        if len(students[sid]["events"]) == 0:
            del students[sid]

        print("Registration cancelled")
    else:
        print("Registration not found")


def event_report():
    print("\nEvent Wise Report")

    for eid, info in events.items():
        total = len(registrations[eid])
        remaining = info[1] - total

        print(info[0])
        print("Registered:", total)
        print("Remaining Seats:", remaining)


def common_participants():
    common = registrations["E101"] & registrations["E102"]

    print("\nCommon Participants:")

    if len(common) == 0:
        print("No common participants")
    else:
        for sid in common:
            print(sid, students[sid]["name"])


def overall_statistics():
    total_students = len(students)
    total_registrations = 0

    for eid in registrations:
        total_registrations += len(registrations[eid])

    print("Total Registered Students:", total_students)
    print("Total Registrations:", total_registrations)


while True:
    print("\n===== UNIVERSITY EVENT REGISTRATION =====")
    print("1. Display Events")
    print("2. Student Registration")
    print("3. Search Student")
    print("4. Cancel Registration")
    print("5. Event Wise Report")
    print("6. Common Participants")
    print("7. Overall Statistics")
    print("8. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_events()

    elif choice == "2":
        register_student()

    elif choice == "3":
        search_student()

    elif choice == "4":
        cancel_registration()

    elif choice == "5":
        event_report()

    elif choice == "6":
        common_participants()

    elif choice == "7":
        overall_statistics()

    elif choice == "8":
        print("Thank you!")
        break

    else:
        print("Invalid choice")