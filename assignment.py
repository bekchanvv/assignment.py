import json
from math import floor


def parse_line(line):
    line = line.strip()
    parts = line.split(",")

    if len(parts) != 2:
        raise ValueError("expected 2 values")

    member = parts[0].strip()
    minutes_text = parts[1].strip()

    if not member:
        raise ValueError("member name must not be empty")

    if not minutes_text.isdigit():
        raise ValueError("minutes must be a whole number")

    minutes = int(minutes_text)

    if minutes < 1 or minutes > 180:
        raise ValueError("minutes must be from 1 to 180")

    return member, minutes


def bonus_points(minutes):
    return floor(minutes / 30)


def load_totals(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}


def main():
    totals = load_totals("totals.json")

    accepted = 0
    rejected = 0
    today_minutes = 0
    errors = []

    try:
        with open("today.csv", "r", encoding="utf-8") as file:
            file.readline()  # Skip the CSV header.
            lines = file.readlines()
    except FileNotFoundError:
        print("File today.csv not found.")
        return

    for line_number, line in enumerate(lines, start=2):
        if not line.strip():
            continue

        try:
            member, minutes = parse_line(line)
            totals[member] = totals.get(member, 0) + minutes
            today_minutes += minutes
            accepted += 1
        except ValueError as error:
            rejected += 1
            errors.append(f"line {line_number}: {error}")

    with open("errors.txt", "w", encoding="utf-8") as file:
        for error in errors:
            file.write(error + "\n")

    with open("totals.json", "w", encoding="utf-8") as file:
        json.dump(totals, file, indent=2)

    with open("history.txt", "a", encoding="utf-8") as file:
        file.write(
            f"{accepted} accepted, {rejected} rejected, "
            f"{today_minutes} minutes\n"
        )

    print(f"Accepted visits: {accepted}")
    print(f"Rejected visits: {rejected}")
    print(f"Minutes today: {today_minutes}")
    print(f"Bonus points earned: {bonus_points(today_minutes)}")
    print("Totals:")

    if totals:
        for member, minutes in totals.items():
            print(f"  {member}: {minutes}")

        top_member = max(totals, key=totals.get)
        print(
            f"Top member: {top_member} "
            f"({totals[top_member]} minutes)"
        )
    else:
        print("  none")


if __name__ == "__main__":
    main()
