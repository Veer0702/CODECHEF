subjects = {}
assignments = []

print("Welcome to my simple Uni Planner")
while True:
    print()
    print("1 Add subject")
    print("2 Show subjects and attendance")
    print("3 Record attendance")
    print("4 Add assignment")
    print("5 Show assignments")
    print("6 Dashboard")
    print("7 Exit")
    choice = input("Choose (1-7): ").strip()

    if choice == "1":
        code = input("Subject code (e.g. CS101): ").strip()
        name = input("Subject name: ").strip()
        prof = input("Professor: ").strip()
        subjects[code] = {"name": name, "prof": prof, "total": 0, "attended": 0}
        print("Added", code, name)

    elif choice == "2":
        if not subjects:
            print("No subjects yet.")
        else:
            for c, s in subjects.items():
                total = s["total"]
                att = s["attended"]
                perc = 0
                if total > 0:
                    perc = round(att / total * 100, 1)
                warn = " <-- LOW" if total > 0 and perc < 75 else ""
                print(c, "-", s["name"], "| Prof:", s["prof"], "|", att, "/", total, f"({perc}%)", warn)

    elif choice == "3":
        if not subjects:
            print("Add a subject first.")
        else:
            print("Codes:", ", ".join(subjects.keys()))
            c = input("Which code had class? ").strip()
            if c not in subjects:
                print("Invalid code.")
            else:
                p = input("Were you present? (y/n): ").strip().lower()
                subjects[c]["total"] += 1
                if p == "y":
                    subjects[c]["attended"] += 1
                print("Recorded for", c)

    elif choice == "4":
        if not subjects:
            print("Add a subject first.")
        else:
            title = input("Assignment title: ").strip()
            print("Codes:", ", ".join(subjects.keys()))
            c = input("Subject code: ").strip()
            if c not in subjects:
                print("Invalid code.")
            else:
                due = input("Due date (any text): ").strip()
                assignments.append({"title": title, "code": c, "due": due, "done": False})
                print("Assignment added.")

    elif choice == "5":
        if not assignments:
            print("No assignments.")
        else:
            for i, a in enumerate(assignments, 1):
                status = "Done" if a["done"] else "Pending"
                print(i, a["title"], "|", a["code"], "| Due:", a["due"], "|", status)

    elif choice == "6":
        print("Subjects and attendance:")
        if not subjects:
            print("No subjects.")
        else:
            for c, s in subjects.items():
                total = s["total"]
                att = s["attended"]
                perc = 0
                if total > 0:
                    perc = round(att / total * 100, 1)
                warn = " <-- LOW" if total > 0 and perc < 75 else ""
                print(c, "-", s["name"], "|", att, "/", total, f"({perc}%)", warn)
        print()
        print("Assignments:")
        if not assignments:
            print("No assignments.")
        else:
            for i, a in enumerate(assignments, 1):
                print(i, a["title"], "|", a["code"], "| Due:", a["due"], "| Done" if a["done"] else "Pending")

    elif choice == "7":
        print("Goodbye. Save screenshots and submit the file.")
        break

    else:
        print("Type a number 1-7.")
