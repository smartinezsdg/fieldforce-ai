# Copyright 2026 Google LLC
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

"""Mock database containing CPG product portfolio, retail accounts, and visit notes."""

PRODUCTS = [
    {
        "sku": "SKU-101",
        "name": "Apex Energy Drink (250ml)",
        "category": "Beverages",
        "target_demographics": ["Gen Z", "Young Adults", "Convenience Shoppers"],
        "list_price": 2.50,
        "wholesale_cost": 1.50,
        "margin_pct": 40.0,
        "description": "High-caffeine energy drink popular among students and young professionals.",
    },
    {
        "sku": "SKU-102",
        "name": "NutriCrunch Protein Bar (Chocolate)",
        "category": "Snacks",
        "target_demographics": ["Fitness", "Health Conscious", "Athletes"],
        "list_price": 3.00,
        "wholesale_cost": 1.95,
        "margin_pct": 35.0,
        "description": "20g protein snack bar for active lifestyles and health enthusiasts.",
    },
    {
        "sku": "SKU-103",
        "name": "PureHydrate Electrolyte Water (1L)",
        "category": "Beverages",
        "target_demographics": ["Families", "Athletes", "Suburban Families"],
        "list_price": 1.80,
        "wholesale_cost": 0.99,
        "margin_pct": 45.0,
        "description": "Zero-sugar electrolyte hydration for daily active and family consumption.",
    },
    {
        "sku": "SKU-104",
        "name": "Organic Trail Mix (200g)",
        "category": "Snacks",
        "target_demographics": ["Suburban Families", "Professionals", "Health Conscious"],
        "list_price": 4.50,
        "wholesale_cost": 2.79,
        "margin_pct": 38.0,
        "description": "Premium organic nuts and dried fruit mix.",
    },
    {
        "sku": "SKU-105",
        "name": "SparkleSpark Citrus Soda (6-pack)",
        "category": "Beverages",
        "target_demographics": ["Value Shoppers", "Families"],
        "list_price": 5.99,
        "wholesale_cost": 4.19,
        "margin_pct": 30.0,
        "description": "Refreshing sparkling citrus beverage for value-driven family households.",
    },
]

ACCOUNTS = [
    {
        "account_id": "ACT-001",
        "name": "Cornerstone Grocery & Deli",
        "type": "Convenience Store",
        "location": "Downtown Central",
        "distance_miles": 1.2,
        "primary_demographics": ["Gen Z", "Young Adults", "Professionals"],
        "daily_sales_velocity": 18,
        "days_since_last_visit": 12,
        "current_inventory": {
            "SKU-101": 3,   # Critical stockout risk
            "SKU-102": 35,
            "SKU-103": 0,   # Unstocked
        },
    },
    {
        "account_id": "ACT-002",
        "name": "Suburban Fresh Supermarket",
        "type": "Supermarket",
        "location": "West Suburbs",
        "distance_miles": 4.8,
        "primary_demographics": ["Suburban Families", "Value Shoppers"],
        "daily_sales_velocity": 35,
        "days_since_last_visit": 5,
        "current_inventory": {
            "SKU-103": 8,   # Low stock
            "SKU-104": 42,
            "SKU-105": 6,   # Low stock
        },
    },
    {
        "account_id": "ACT-003",
        "name": "FitLife Gym & Health Mart",
        "type": "Specialty Retail",
        "location": "Midtown Fitness Hub",
        "distance_miles": 2.5,
        "primary_demographics": ["Fitness", "Health Conscious", "Athletes"],
        "daily_sales_velocity": 22,
        "days_since_last_visit": 16,
        "current_inventory": {
            "SKU-102": 2,   # Critical stockout risk
            "SKU-103": 50,
            "SKU-104": 0,   # Unstocked
        },
    },
    {
        "account_id": "ACT-004",
        "name": "Metro Wholesale Distributors",
        "type": "Distributor",
        "location": "Industrial Park East",
        "distance_miles": 8.1,
        "primary_demographics": ["Value Shoppers", "Wholesale Buyers"],
        "daily_sales_velocity": 120,
        "days_since_last_visit": 2,
        "current_inventory": {
            "SKU-101": 180,
            "SKU-105": 90,
        },
    },
]

VISIT_NOTES = {
    "ACT-001": [
        {"date": "2026-07-24", "note": "Store manager interested in high-energy beverage promos for local college students."}
    ],
    "ACT-003": [
        {"date": "2026-07-20", "note": "Requested display rack near gym checkout for protein snacks."}
    ]
}
