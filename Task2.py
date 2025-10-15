import csv

with open("student_performancee.csv", newline='', encoding='utf-8') as file:
    reader = list(csv.DictReader(file, delimiter=';'))

column = 'total_score'

def selection_sort(data, key):
    n = len(data)
    for i in range(n - 1):
        min_index = i
        for j in range(i + 1, n):

            if float(data[j][key].replace(',', '.')) < float(data[min_index][key].replace(',', '.')):
                min_index = j
        data[i], data[min_index] = data[min_index], data[i]
    return data

sorted_data = selection_sort(reader, column)

for row in sorted_data:
    print(row[column], row)
with open("student_performance_sorted.csv", "w", newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=reader[0].keys(), delimiter=';')
    writer.writeheader()
    writer.writerows(sorted_data)
