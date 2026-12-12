# name:Ahmed

TANK_SIZE = 1000
PUMP_RATE = 85

water = 120
minutes = 0

while water < TANK_SIZE:
    water += PUMP_RATE
    minutes += 1

print("Part 1")
print("Minutes:", minutes)
print("Litres in tank:", water)
print("Overflow:", water - TANK_SIZE)

readings = [42, 38, -1, 55, 61, -1, 47, 70, 0, 33]

errors = 0
total = 0
count = 0
highest = 0
days_50_or_more = 0

for reading in readings:
    if reading == 0:
        break
    if reading == -1:
        errors += 1
        continue

    total += reading
    count += 1

    if reading > highest:
        highest = reading

    if reading >= 50:
        days_50_or_more += 1

average = total / count

print("Part 2")
print("Valid readings:", count)
print("Errors:", errors)
print("Total:", total)
print(f"Average: {average:.2f}")
print("Highest:", highest)
print("Days with 50 or more:", days_50_or_more)

print("Part 3")
for row in range(1, 5):
    for col in range(1, 6):
        print(row * col, end=" ")
    print()

print("Part 4")
entries = 0
ignored = 0
total_used = 0.0

while True:
    answer = input("Litres used (or done): ")

    if answer == "done":
        break

    amount = float(answer)

    if amount < 0:
        print("Ignored: negative")
        ignored += 1
        continue

    total_used += amount
    entries += 1

if entries > 0:
    average_used = total_used / entries
    print(f"{entries} entries, {ignored} ignored, total {total_used:g}, average {average_used:.2f}")
else:
    print("No entries")