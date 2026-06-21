import csv

def save_to_csv(data: list, filename: str):
    with open(filename, 'w', newline='') as f:
        writer  = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

