import csv
data = []
with open("insurance.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["charges"] = float(row["charges"])
        data.append(row)
for i in range(len(data) - 1):
    for j in range(len(data) - i - 1):
        if data[j]["charges"] > data[j + 1]["charges"]:
            data[j], data[j + 1] = data[j + 1], data[j]

for record in data:
    print(record)
