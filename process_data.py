import csv
import json
from collections import defaultdict
import os

input_file = 're-curves-21071726-01-06-2024-28-02-2026.csv'
output_file = 'daily_data.json'

# Dictionary to hold consumption and production for each day
daily_totals = defaultdict(lambda: {'consumption': 0.0, 'production': 0.0})

print(f"Reading from {input_file}...")

with open(input_file, mode='r', encoding='utf-8') as f:
    reader = csv.reader(f, delimiter=';')
    headers = next(reader)
    
    for row in reader:
        if len(row) < 3:
            continue
            
        date_str = row[0]
        # Extract just the date part (YYYY-MM-DD), which is the first 10 chars
        day = date_str[:10]
        
        try:
            consumption = float(row[1])
            production = float(row[2])
            
            daily_totals[day]['consumption'] += consumption
            daily_totals[day]['production'] += production
        except ValueError:
            # Skip rows with invalid numeric data
            pass

# Convert the grouped data into a sorted list of dictionaries suitable for JSON output
output_data = []
for day in sorted(daily_totals.keys()):
    output_data.append({
        'date': day,
        'consumption': round(daily_totals[day]['consumption'], 3),
        'production': round(daily_totals[day]['production'], 3)
    })

# Write the JSON data to the output file
with open(output_file, mode='w', encoding='utf-8') as f:
    json.dump(output_data, f, indent=2)

print(f"Successfully processed {len(output_data)} days of data.")
print(f"Data saved to {os.path.abspath(output_file)}")
