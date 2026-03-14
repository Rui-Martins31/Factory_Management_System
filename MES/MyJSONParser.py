import json

def json_to_dict(file_path):
    try:
        with open(file_path, 'r') as file:
            data = json.load(file)  # Converts JSON to Python list of dicts
        return data
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        return None
    except json.JSONDecodeError:
        print("Error: Invalid JSON format")
        return None

# Example usage
file_path = "orders.json"
orders_dict = json_to_dict(file_path)

if orders_dict:
    for order in orders_dict:
        print(order)  # Print the resulting list of dictionaries