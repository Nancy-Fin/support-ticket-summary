import csv

status_counts = {}
category_counts = {}
total_hours = 0
resolved_count = 0

with open("tickets.csv") as file:
    reader = csv.DictReader(file)
    for row in reader:
        status = row["status"]
        category = row["category"]

        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1

        if category in category_counts:
            category_counts[category] += 1
        else:
            category_counts[category] = 1

        if row["resolution_hours"] != "":
            total_hours += float(row["resolution_hours"])
            resolved_count += 1

print("Support ticket summary")
print("----------------------")

print("Tickets by status:")
for status, count in status_counts.items():
    print(f"  {status}: {count}")

print("Tickets by category:")
for category, count in category_counts.items():
    print(f"  {category}: {count}")

average_hours = total_hours / resolved_count
print(f"Average resolution time: {average_hours:.1f} hours")