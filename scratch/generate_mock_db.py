import json
import random

# 15 Products across 5 categories
PRODUCTS = [
    # Category 1: Energy & Soft Drinks
    {
        "sku": "SKU-101",
        "name": "Apex Energy Drink (250ml)",
        "category": "Energy & Soft Drinks",
        "target_demographics": ["Gen Z", "Young Adults", "Convenience Shoppers"],
        "list_price": 2.50,
        "wholesale_cost": 1.50,
        "margin_pct": 40.0,
        "description": "High-caffeine energy drink popular among students and commuters.",
    },
    {
        "sku": "SKU-102",
        "name": "SparkleSpark Citrus Soda (6-pack)",
        "category": "Energy & Soft Drinks",
        "target_demographics": ["Value Shoppers", "Families"],
        "list_price": 5.99,
        "wholesale_cost": 4.19,
        "margin_pct": 30.0,
        "description": "Refreshing sparkling citrus beverage for family households.",
    },
    {
        "sku": "SKU-103",
        "name": "VoltCola Zero Sugar (355ml)",
        "category": "Energy & Soft Drinks",
        "target_demographics": ["Gen Z", "Young Professionals", "Health Conscious"],
        "list_price": 2.25,
        "wholesale_cost": 1.35,
        "margin_pct": 40.0,
        "description": "Crisp zero-sugar cola targeted at urban office workers and youth.",
    },

    # Category 2: Healthy Snacks
    {
        "sku": "SKU-104",
        "name": "NutriCrunch Protein Bar (Chocolate)",
        "category": "Healthy Snacks",
        "target_demographics": ["Fitness", "Health Conscious", "Athletes"],
        "list_price": 3.00,
        "wholesale_cost": 1.95,
        "margin_pct": 35.0,
        "description": "20g protein snack bar for active gym goers.",
    },
    {
        "sku": "SKU-105",
        "name": "Organic Trail Mix (200g)",
        "category": "Healthy Snacks",
        "target_demographics": ["Suburban Families", "Professionals", "Health Conscious"],
        "list_price": 4.50,
        "wholesale_cost": 2.79,
        "margin_pct": 38.0,
        "description": "Premium organic nuts and dried fruit mix.",
    },
    {
        "sku": "SKU-106",
        "name": "SeaSalt Kale Chips (50g)",
        "category": "Healthy Snacks",
        "target_demographics": ["Health Conscious", "Gourmet", "High Income"],
        "list_price": 3.99,
        "wholesale_cost": 2.39,
        "margin_pct": 40.1,
        "description": "Air-dried organic kale chips with Mediterranean sea salt.",
    },

    # Category 3: Hydration & Premium Waters
    {
        "sku": "SKU-107",
        "name": "PureHydrate Electrolyte Water (1L)",
        "category": "Hydration & Premium Waters",
        "target_demographics": ["Families", "Athletes", "Suburban Families"],
        "list_price": 1.80,
        "wholesale_cost": 0.99,
        "margin_pct": 45.0,
        "description": "Zero-sugar electrolyte hydration for daily active consumption.",
    },
    {
        "sku": "SKU-108",
        "name": "GlacierAlps Sparkling Spring Water (750ml)",
        "category": "Hydration & Premium Waters",
        "target_demographics": ["High Income", "Gourmet", "Professionals"],
        "list_price": 3.50,
        "wholesale_cost": 1.90,
        "margin_pct": 45.7,
        "description": "Imported sparkling mountain mineral water in glass bottle.",
    },
    {
        "sku": "SKU-109",
        "name": "CocoFresh Organic Coconut Water (500ml)",
        "category": "Hydration & Premium Waters",
        "target_demographics": ["Fitness", "Gen Z", "Young Adults"],
        "list_price": 3.25,
        "wholesale_cost": 1.95,
        "margin_pct": 40.0,
        "description": "100% pure organic coconut water rich in natural potassium.",
    },

    # Category 4: Specialty Dairy & Plant Milk
    {
        "sku": "SKU-110",
        "name": "OatLuxe Barista Oat Milk (1L)",
        "category": "Specialty Dairy & Plant Milk",
        "target_demographics": ["Gen Z", "Young Professionals", "Coffee Lovers"],
        "list_price": 4.99,
        "wholesale_cost": 3.10,
        "margin_pct": 37.9,
        "description": "Creamy barista-grade oat milk designed for specialty coffee drinks.",
    },
    {
        "sku": "SKU-111",
        "name": "AlmondBreeze Vanilla Milk (1L)",
        "category": "Specialty Dairy & Plant Milk",
        "target_demographics": ["Families", "Health Conscious"],
        "list_price": 3.99,
        "wholesale_cost": 2.50,
        "margin_pct": 37.3,
        "description": "Unsweetened vanilla almond milk fortified with calcium and Vitamin D.",
    },
    {
        "sku": "SKU-112",
        "name": "GreekPro Vanilla Greek Yogurt (150g)",
        "category": "Specialty Dairy & Plant Milk",
        "target_demographics": ["Fitness", "Health Conscious", "Families"],
        "list_price": 2.19,
        "wholesale_cost": 1.30,
        "margin_pct": 40.6,
        "description": "High-protein authentic Greek yogurt made with whole milk.",
    },

    # Category 5: Gourmet & Functional Pantry
    {
        "sku": "SKU-113",
        "name": "Artisan Dark Chocolate 85% (80g)",
        "category": "Gourmet & Functional Pantry",
        "target_demographics": ["High Income", "Gourmet", "Professionals"],
        "list_price": 4.25,
        "wholesale_cost": 2.55,
        "margin_pct": 40.0,
        "description": "Fair-trade organic dark chocolate infused with sea salt.",
    },
    {
        "sku": "SKU-114",
        "name": "MatchaZen Green Tea Powder (50g)",
        "category": "Gourmet & Functional Pantry",
        "target_demographics": ["Gen Z", "Health Conscious", "Young Professionals"],
        "list_price": 12.99,
        "wholesale_cost": 7.50,
        "margin_pct": 42.3,
        "description": "Ceremonial grade ceremonial matcha powder for lattes and smoothies.",
    },
    {
        "sku": "SKU-115",
        "name": "HoneyGold Organic Raw Honey (350g)",
        "category": "Gourmet & Functional Pantry",
        "target_demographics": ["Families", "Gourmet", "Health Conscious"],
        "list_price": 7.99,
        "wholesale_cost": 4.79,
        "margin_pct": 40.1,
        "description": "Unfiltered raw wildflower honey harvested from local cooperatives.",
    },
]

# NYC Neighborhoods & Sections
NYC_NEIGHBORHOODS = [
    # Manhattan
    {"borough": "Manhattan", "neighborhood": "Midtown East", "distance_base": 0.8, "demographics": ["Professionals", "High Income", "Commuters"], "types": ["Gourmet Deli", "Convenience Store", "Pharmacy & Mart"]},
    {"borough": "Manhattan", "neighborhood": "SoHo & TriBeCa", "distance_base": 2.5, "demographics": ["High Income", "Gen Z", "Gourmet"], "types": ["Specialty Retail", "Gourmet Deli", "Boutique Supermarket"]},
    {"borough": "Manhattan", "neighborhood": "Harlem & Morningside", "distance_base": 5.2, "demographics": ["Young Adults", "Families", "Value Shoppers"], "types": ["Bodega / Convenience", "Supermarket", "Pharmacy & Mart"]},
    {"borough": "Manhattan", "neighborhood": "Upper East Side", "distance_base": 3.1, "demographics": ["High Income", "Suburban Families", "Professionals"], "types": ["Gourmet Deli", "Boutique Supermarket", "Specialty Retail"]},
    {"borough": "Manhattan", "neighborhood": "Financial District", "distance_base": 3.8, "demographics": ["Professionals", "Gen Z", "Young Adults"], "types": ["Convenience Store", "Gourmet Deli", "Pharmacy & Mart"]},

    # Brooklyn
    {"borough": "Brooklyn", "neighborhood": "Williamsburg", "distance_base": 4.1, "demographics": ["Gen Z", "Young Professionals", "Coffee Lovers"], "types": ["Bodega / Convenience", "Specialty Retail", "Gourmet Deli"]},
    {"borough": "Brooklyn", "neighborhood": "Bushwick", "distance_base": 5.5, "demographics": ["Gen Z", "Young Adults", "Value Shoppers"], "types": ["Bodega / Convenience", "Supermarket"]},
    {"borough": "Brooklyn", "neighborhood": "Park Slope", "distance_base": 6.2, "demographics": ["Families", "Suburban Families", "Health Conscious"], "types": ["Boutique Supermarket", "Specialty Retail", "Gourmet Deli"]},
    {"borough": "Brooklyn", "neighborhood": "DUMBO & Brooklyn Heights", "distance_base": 3.9, "demographics": ["High Income", "Professionals", "Coffee Lovers"], "types": ["Gourmet Deli", "Specialty Retail"]},

    # Queens
    {"borough": "Queens", "neighborhood": "Astoria", "distance_base": 4.8, "demographics": ["Young Professionals", "Gen Z", "Families"], "types": ["Bodega / Convenience", "Supermarket", "Gourmet Deli"]},
    {"borough": "Queens", "neighborhood": "Long Island City", "distance_base": 3.2, "demographics": ["Young Professionals", "Gen Z", "Fitness"], "types": ["Convenience Store", "Specialty Retail", "Pharmacy & Mart"]},
    {"borough": "Queens", "neighborhood": "Flushing", "distance_base": 9.5, "demographics": ["Families", "Value Shoppers", "Wholesale Buyers"], "types": ["Supermarket", "Distributor", "Pharmacy & Mart"]},

    # The Bronx
    {"borough": "Bronx", "neighborhood": "South Bronx & Mott Haven", "distance_base": 8.0, "demographics": ["Value Shoppers", "Families", "Commuters"], "types": ["Bodega / Convenience", "Supermarket"]},
    {"borough": "Bronx", "neighborhood": "Riverdale", "distance_base": 12.0, "demographics": ["Suburban Families", "High Income"], "types": ["Boutique Supermarket", "Pharmacy & Mart"]},

    # Staten Island
    {"borough": "Staten Island", "neighborhood": "St. George & North Shore", "distance_base": 14.5, "demographics": ["Suburban Families", "Value Shoppers"], "types": ["Supermarket", "Distributor"]},
]

STORE_NAME_PREFIXES = [
    "Metro", "Empire", "Gotham", "Hudson", "Liberty", "Big Apple", "Central", "Urban",
    "Broadway", "Boro", "Crown", "Heritage", "Prime", "Neighborhood", "Apex", "City",
    "Sunlight", "Evergreen", "Starlight", "Borough"
]

STORE_NAME_SUFFIXES = [
    "Market", "Deli & Grocery", "Bodega", "Supermarket", "Health Hub", "Express Mart",
    "Distributors", "Gourmet Pantry", "Organics", "Corner Store", "Provisions", "Supply Co."
]

random.seed(42)  # Deterministic high-quality generation

accounts = []
for i in range(1, 201):
    acc_id = f"ACT-{i:03d}"
    area = NYC_NEIGHBORHOODS[(i - 1) % len(NYC_NEIGHBORHOODS)]
    
    prefix = STORE_NAME_PREFIXES[i % len(STORE_NAME_PREFIXES)]
    suffix = STORE_NAME_SUFFIXES[(i * 3) % len(STORE_NAME_SUFFIXES)]
    store_name = f"{prefix} {suffix} ({area['neighborhood']})"
    
    store_type = area["types"][i % len(area["types"])]
    distance = round(area["distance_base"] + random.uniform(-0.5, 0.9), 1)
    if distance < 0.3:
        distance = 0.5

    days_since_visit = random.randint(1, 30)
    sales_velocity = random.randint(8, 110) if store_type != "Distributor" else random.randint(120, 350)
    
    # Inventory for 6 to 12 SKUs per account
    num_skus = random.randint(6, 12)
    selected_skus = random.sample([p["sku"] for p in PRODUCTS], num_skus)
    
    inventory = {}
    for sku in selected_skus:
        # Create some critical stockouts and low stock
        roll = random.random()
        if roll < 0.12:
            qty = 0  # Out of stock
        elif roll < 0.30:
            qty = random.randint(1, 5)  # Critical low
        elif roll < 0.50:
            qty = random.randint(6, 15)  # Low stock
        else:
            qty = random.randint(16, 80)
        inventory[sku] = qty

    accounts.append({
        "account_id": acc_id,
        "name": store_name,
        "type": store_type,
        "borough": area["borough"],
        "neighborhood": area["neighborhood"],
        "location": f"{area['neighborhood']}, {area['borough']}, NYC",
        "distance_miles": distance,
        "primary_demographics": area["demographics"],
        "daily_sales_velocity": sales_velocity,
        "days_since_last_visit": days_since_visit,
        "current_inventory": inventory,
    })

# Sample visit notes for top accounts
visit_notes = {
    "ACT-001": [
        {"date": "2026-07-24", "note": "Store manager interested in high-energy beverage promos for local college students."}
    ],
    "ACT-005": [
        {"date": "2026-07-28", "note": "Requested display rack near checkout for OatLuxe Barista Oat Milk."}
    ],
    "ACT-012": [
        {"date": "2026-08-01", "note": "Manager noted high demand for organic trail mix and protein bars."}
    ]
}

# Generate mock_db.py content
python_code = f'''# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Mock database containing 15 CPG products across 5 categories and 200 NYC retail accounts."""

PRODUCTS = {json.dumps(PRODUCTS, indent=4)}

ACCOUNTS = {json.dumps(accounts, indent=4)}

VISIT_NOTES = {json.dumps(visit_notes, indent=4)}
'''

with open("/home/user/build-with-gemini/fieldforce-ai/app/mock_db.py", "w") as f:
    f.write(python_code)

print("Successfully generated 15 products and 200 NYC accounts in mock_db.py!")
