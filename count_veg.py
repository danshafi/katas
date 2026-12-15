def count_veg(vegetables, veggie):
    total = 0

    for veg in vegetables:
        if veg["type"] == veggie:
            total += veg["quantity"]

    return total

print(count_veg([
  {"name": "Parsnip", "type": "root", "quantity": 4},
  {"name": "Broccoli", "type": "brassica", "quantity": 1},
  {"name": "Carrot", "type": "root", "quantity": 5},
  {"name": "Onion", "type": "bulb", "quantity": 3},
  {"name": "Chard", "type": "leaf", "quantity": 3},
  {"name": "Runner beans", "type": "legume", "quantity": 8}
], "root"))