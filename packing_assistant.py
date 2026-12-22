
def generate_packing_list(destination, days, travel_style, preferences=None):

    days = int(days)
    travel_style = travel_style.strip().lower()
    preferences = preferences or []

    packing_list = {
        "Essential Items": [
            "Clothes",
            "Comfortable footwear",
            "Toothbrush and toothpaste",
            "Soap and shampoo",
            "Towel",
            "Mobile charger",
            "Power bank",
            "Wallet and cash",
            "Identity proof",
            "Water bottle"
        ],

        "Travel Essentials": [
            "Travel bag",
            "Personal medicines",
            "Sunglasses",
            "Sunscreen",
            "Hand sanitizer"
        ],

        "Activity Based Items": []
    }

    # Photography items
    if "photography" in [p.lower() for p in preferences]:
        packing_list["Activity Based Items"].extend([
            "Camera",
            "Extra memory card",
            "Camera battery"
        ])

    # Trekking items
    if "trekking" in [p.lower() for p in preferences]:
        packing_list["Activity Based Items"].extend([
            "Trekking shoes",
            "Small backpack",
            "Cap",
            "Energy snacks"
        ])

    # Wildlife items
    if "wildlife" in [p.lower() for p in preferences]:
        packing_list["Activity Based Items"].extend([
            "Binoculars",
            "Camera",
            "Neutral colour clothes"
        ])

    # Water activities
    if "water activities" in [p.lower() for p in preferences]:
        packing_list["Activity Based Items"].extend([
            "Swimwear",
            "Extra clothes",
            "Waterproof bag"
        ])

    # Sightseeing
    if "sightseeing" in [p.lower() for p in preferences]:
        packing_list["Activity Based Items"].extend([
            "Comfortable walking shoes",
            "Sunglasses",
            "Small day bag"
        ])

    # Avoid duplicate items
    for category in packing_list:
        packing_list[category] = list(
            dict.fromkeys(packing_list[category])
        )

    return packing_list
