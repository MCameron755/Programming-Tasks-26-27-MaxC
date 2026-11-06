"""
TASK: 02 Dictionary Data Merger

# Please refer to the python file with dictionaries in
Given two dictionaries:
- Merge them by summing matching keys
- Present them to the user

TODO:
- Fill in functions
- Add demonstration code under `if __name__ == "__main__":`
"""

dict1 = {
    "Apples": {"price": 0.50, "quantity": 120, "delivery_date": "2025-02-10"},
    "Bananas": {"price": 0.30, "quantity": 200, "delivery_date": "2025-02-09"},
    "Milk": {"price": 1.20, "quantity": 85, "delivery_date": "2025-02-11"},
    "Bread": {"price": 1.00, "quantity": 60, "delivery_date": "2025-02-08"},
    "Eggs": {"price": 2.10, "quantity": 40, "delivery_date": "2025-02-12"},
    "Chicken": {"price": 5.50, "quantity": 35, "delivery_date": "2025-02-10"},
    "Rice": {"price": 1.80, "quantity": 75, "delivery_date": "2025-02-06"},
    "Pasta": {"price": 1.20, "quantity": 90, "delivery_date": "2025-02-07"},
    "Tomatoes": {"price": 0.90, "quantity": 140, "delivery_date": "2025-02-11"},
    "Potatoes": {"price": 0.40, "quantity": 160, "delivery_date": "2025-02-10"},
    "Cereal": {"price": 2.50, "quantity": 55, "delivery_date": "2025-02-09"},
    "Orange Juice": {"price": 2.00, "quantity": 70, "delivery_date": "2025-02-09"},
    "Butter": {"price": 1.70, "quantity": 45, "delivery_date": "2025-02-12"},
    "Cheese": {"price": 2.80, "quantity": 50, "delivery_date": "2025-02-10"},
    "Yogurt": {"price": 0.90, "quantity": 110, "delivery_date": "2025-02-08"},
    "Sugar": {"price": 1.10, "quantity": 95, "delivery_date": "2025-02-11"},
    "Flour": {"price": 1.00, "quantity": 100, "delivery_date": "2025-02-10"},
    "Coffee": {"price": 3.90, "quantity": 40, "delivery_date": "2025-02-09"},
    "Tea": {"price": 2.20, "quantity": 85, "delivery_date": "2025-02-11"},
    "Water Bottles (6-pack)": {"price": 2.50, "quantity": 120, "delivery_date": "2025-02-08"}
}
dict2 = {
    "Sofa": {"price": 450.00, "quantity": 12, "delivery_date": "2025-03-01"},
    "Armchair": {"price": 180.00, "quantity": 20, "delivery_date": "2025-02-28"},
    "Dining Table": {"price": 350.00, "quantity": 8, "delivery_date": "2025-03-03"},
    "Dining Chair": {"price": 60.00, "quantity": 40, "delivery_date": "2025-03-02"},
    "Bed Frame": {"price": 300.00, "quantity": 10, "delivery_date": "2025-03-05"},
    "Mattress": {"price": 250.00, "quantity": 15, "delivery_date": "2025-03-04"},
    "Wardrobe": {"price": 500.00, "quantity": 6, "delivery_date": "2025-03-02"},
    "Desk": {"price": 120.00, "quantity": 25, "delivery_date": "2025-02-27"},
    "Office Chair": {"price": 90.00, "quantity": 30, "delivery_date": "2025-03-01"},
    "Bookshelf": {"price": 80.00, "quantity": 18, "delivery_date": "2025-02-28"},
    "Coffee Table": {"price": 70.00, "quantity": 22, "delivery_date": "2025-03-03"},
    "TV Stand": {"price": 95.00, "quantity": 14, "delivery_date": "2025-03-02"},
    "Chest of Drawers": {"price": 160.00, "quantity": 12, "delivery_date": "2025-03-05"},
    "Nightstand": {"price": 45.00, "quantity": 35, "delivery_date": "2025-02-27"},
    "Shoe Rack": {"price": 35.00, "quantity": 28, "delivery_date": "2025-02-29"},
    "Mirror": {"price": 55.00, "quantity": 18, "delivery_date": "2025-03-03"},
    "Lamp": {"price": 25.00, "quantity": 50, "delivery_date": "2025-02-27"},
    "Rug": {"price": 80.00, "quantity": 16, "delivery_date": "2025-03-01"},
    "Cupboard": {"price": 220.00, "quantity": 7, "delivery_date": "2025-03-04"},
    "Stool": {"price": 20.00, "quantity": 45, "delivery_date": "2025-02-28"}
}

mergeddict = {}
allkeys = set(dict1.keys() | dict2.keys())
for key in allkeys:
    mergeddict[key] = dict1.get(key, 0) + dict2.get(key, 0)
    print("Dictionary 1:", dict1)
    print("Dictionary 2:", dict2)
    print("Merged Dictionary:", mergeddict)