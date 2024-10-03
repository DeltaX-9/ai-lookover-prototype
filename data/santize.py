import csv
import json

# Function to convert CSV to JSON
def csv_to_json(csv_file):
    data = {}
    with open(csv_file, mode='r') as file:
        # Reading the CSV file
        csv_reader = csv.DictReader(file)
        # Looping through the rows
        for row in csv_reader:
            state_name = row["st_nm"]
            data[state_name] = {
                "state_code": row["state_code"],
                "Number of Attacks": row["Number of Attacks"],
                "Type of Attack": row["Type of Attack"],
                "Severity": row["Severity"],
                "Active Threats": row["Active Threats"]
            }
    return json.dumps(data, indent=4)

# Example usage
csv_file = "cyberattack_cases_india.csv"
json_data = csv_to_json(csv_file)

# Save the JSON data to a file
with open("cyberattack_cases_india.json", "w") as file:
    file.write(json_data)

## print(json_data)