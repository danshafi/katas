def count_veg(vegetables, veggie):
    total = 0

    # loop over the array of dictionaries
    for veg in vegetables:
        # veg is each dictionary, we can then search the dictionary using square bracket notation
        if veg["type"] == veggie:
            # we then use square bracket notation again to look for the quantity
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