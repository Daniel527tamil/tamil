import uuid
from datetime import datetime

LISTINGS = []


# ----------------------------
# CREATE PRODUCT LISTING
# ----------------------------

def create_listing(farmer, product, price_per_unit, quantity, location):
    listing_id = str(uuid.uuid4())

    listing = {
        "listing_id": listing_id,
        "farmer": farmer,
        "product": product,
        "price_per_unit": price_per_unit,
        "quantity": quantity,
        "location": location,
        "created_at": datetime.now().isoformat()
    }

    LISTINGS.append(listing)

    return {
        "message": "Product listed successfully",
        "listing": listing
    }


# ----------------------------
# GET ALL LISTINGS
# ----------------------------

def get_listings():
    return LISTINGS


# ----------------------------
# SEARCH PRODUCTS
# ----------------------------

def search_listings(query):
    return [
        l for l in LISTINGS
        if query.lower() in l["product"].lower()
    ]