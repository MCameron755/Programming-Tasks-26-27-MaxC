"""
TASK: 05 Json Writer Reader

# Do some research into JSON
Prompt user for:
- Name
- Price
- Quantity
Store items into a JSON file with proper formatting
Then allow the user to open and convert to list of dictionaries and output the summary with averages.

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

import json

filename = "items.json"
def collect_items():
    items = []
    print("Enter item details (type 'done' to finish):")
    while True:
        name = input("Enter item name: ")
        if name.lower() == 'done':
            break
        if not name:
            print("Name cannot be empty. Please try again.")
            continue