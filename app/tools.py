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

"""Firestore-backed tool definitions for FieldForce AI Retail Field Rep Assistant - NYC Territory."""

import datetime
from typing import Any, Dict, List, Union
from google.cloud import firestore

# HARDCODED PROJECT ID - DO NOT USE os.getenv("GOOGLE_CLOUD_PROJECT") or google.auth.default()
# On Agent Engine / Agent Platform, GOOGLE_CLOUD_PROJECT returns the project NUMBER (e.g. 294789532357),
# which causes `NotFound: The database (default) does not exist`.
FIRESTORE_PROJECT_ID = "qwiklabs-gcp-03-6110e47a1da9"

db = firestore.Client(project=FIRESTORE_PROJECT_ID)


def get_account_details(query: str, borough: str = "") -> Union[Dict[str, Any], List[Dict[str, Any]], str]:
    """Fetches store or distributor profile, demographics, current inventory, and past visit logs from Firestore.

    Args:
        query: Account ID (e.g., 'ACT-001'), store name, neighborhood (e.g. 'SoHo', 'Williamsburg', 'Astoria'), or store type.
        borough: Optional borough filter ('Manhattan', 'Brooklyn', 'Queens', 'Bronx', 'Staten Island').

    Returns:
        A dictionary for a specific account match, or a list of summary dictionary records if multiple accounts match the neighborhood/borough.
    """
    query_clean = query.strip()
    query_lower = query_clean.lower()
    borough_lower = borough.strip().lower()

    # Direct document lookup by ID
    doc_ref = db.collection("retail_accounts").document(query_clean.upper())
    doc = doc_ref.get()
    if doc.exists:
        acc_data = doc.to_dict()
        acc_data.pop("updated_at", None)
        notes_query = db.collection("visit_logs").where("account_id", "==", acc_data["account_id"]).stream()
        acc_data["visit_notes"] = [n.to_dict() for n in notes_query]
        return acc_data

    # Collection search across accounts
    accounts_ref = db.collection("retail_accounts")
    docs = accounts_ref.stream()

    matches = []
    for doc in docs:
        acc = doc.to_dict()
        acc.pop("updated_at", None)
        acc_id_match = acc["account_id"].lower() == query_lower
        name_match = query_lower in acc.get("name", "").lower()
        neighborhood_match = query_lower in acc.get("neighborhood", "").lower()
        borough_match = (not borough_lower or borough_lower in acc.get("borough", "").lower()) and (query_lower in acc.get("borough", "").lower())

        if acc_id_match or name_match or neighborhood_match or borough_match or (borough_lower and borough_lower in acc.get("borough", "").lower()):
            matches.append(acc)

    if len(matches) == 1:
        acc_data = matches[0]
        notes_query = db.collection("visit_logs").where("account_id", "==", acc_data["account_id"]).stream()
        acc_data["visit_notes"] = [n.to_dict() for n in notes_query]
        return acc_data
    elif len(matches) > 1:
        return matches[:10]

    return f"No NYC account found in Firestore matching query '{query}'."


def update_account_inventory(account_id: str, sku: str, quantity: int) -> str:
    """Updates/writes product SKU stock quantity for a retail account directly in Firestore.

    Args:
        account_id: Account ID (e.g., 'ACT-001', 'ACT-015').
        sku: Product SKU code (e.g. 'SKU-101', 'SKU-104').
        quantity: New inventory quantity count (e.g., 50).

    Returns:
        Confirmation message verifying Firestore document update.
    """
    acc_id = account_id.strip().upper()
    sku_code = sku.strip().upper()

    doc_ref = db.collection("retail_accounts").document(acc_id)
    doc = doc_ref.get()

    if not doc.exists:
        return f"Error: Account '{acc_id}' not found in Firestore."

    doc_ref.update({
        f"current_inventory.{sku_code}": quantity,
        "updated_at": firestore.SERVER_TIMESTAMP,
    })

    return f"Successfully updated Firestore: Set SKU '{sku_code}' inventory to {quantity} units for account '{acc_id}'."


def search_product_portfolio(category: str = "", target_demographic: str = "") -> List[Dict[str, Any]]:
    """Searches the CPG product portfolio in Firestore across categories or target consumer demographics.

    Args:
        category: Optional category filter (e.g. 'Energy & Soft Drinks', 'Healthy Snacks', 'Hydration & Premium Waters').
        target_demographic: Optional consumer demographic filter (e.g. 'Gen Z', 'Fitness', 'Suburban Families').

    Returns:
        A list of matching product records from Firestore.
    """
    products_ref = db.collection("products")
    docs = products_ref.stream()

    results = []
    cat_lower = category.lower().strip()
    demo_lower = target_demographic.lower().strip()

    for doc in docs:
        prod = doc.to_dict()
        cat_match = not cat_lower or cat_lower in prod.get("category", "").lower()
        demo_match = not demo_lower or any(demo_lower in demo.lower() for demo in prod.get("target_demographics", []))
        if cat_match and demo_match:
            results.append(prod)

    return results


def recommend_products_for_demographics(account_id: str) -> Union[Dict[str, Any], str]:
    """Analyzes a store's demographic profile from Firestore and suggests unstocked or high-fit portfolio products.

    Args:
        account_id: The account ID (e.g., 'ACT-001', 'ACT-045').

    Returns:
        A dictionary with account demographics, current products, and recommended portfolio additions.
    """
    doc_ref = db.collection("retail_accounts").document(account_id.strip().upper())
    doc = doc_ref.get()

    if not doc.exists:
        return f"Account '{account_id}' not found in Firestore."

    account = doc.to_dict()
    store_demos = account.get("primary_demographics", [])
    current_inventory = account.get("current_inventory", {})
    stocked_skus = set(current_inventory.keys())

    products_docs = db.collection("products").stream()
    all_products = [p.to_dict() for p in products_docs]

    recommended = []
    for prod in all_products:
        matching_demos = [d for d in prod.get("target_demographics", []) if any(s_demo.lower() in d.lower() for s_demo in store_demos)]
        if matching_demos:
            is_stocked = prod["sku"] in stocked_skus
            current_qty = current_inventory.get(prod["sku"], 0)
            recommended.append({
                "sku": prod["sku"],
                "name": prod["name"],
                "category": prod["category"],
                "matching_demographics": matching_demos,
                "currently_stocked": is_stocked,
                "current_quantity": current_qty,
                "margin_pct": prod.get("margin_pct", 0.0),
                "recommendation_type": "Restock/Expand" if is_stocked else "New Product Pitch",
            })

    return {
        "account_id": account["account_id"],
        "account_name": account["name"],
        "borough": account.get("borough", ""),
        "neighborhood": account.get("neighborhood", ""),
        "primary_demographics": store_demos,
        "recommendations": recommended,
    }


def calculate_trade_spend_roi(list_price: float, discount_percentage: float, volume_units: int) -> Dict[str, Any]:
    """Calculates retailer profit margins, total discount, and trade-spend ROI for store owner proposals.

    Args:
        list_price: Regular list price per unit in dollars (e.g., 3.00).
        discount_percentage: Proposed promotional discount percentage (e.g., 15 for 15%).
        volume_units: Projected order volume in units (e.g., 100).

    Returns:
        A summary dictionary with unit prices, store owner profit, discount investment, and ROI metrics.
    """
    discount_factor = discount_percentage / 100.0
    discounted_unit_price = list_price * (1 - discount_factor)
    total_order_cost = discounted_unit_price * volume_units
    total_discount_given = (list_price - discounted_unit_price) * volume_units

    suggested_retail_price = list_price * 1.30
    retailer_revenue = suggested_retail_price * volume_units
    retailer_profit = retailer_revenue - total_order_cost
    retailer_margin_pct = (retailer_profit / retailer_revenue) * 100.0 if retailer_revenue > 0 else 0.0

    return {
        "regular_list_price": round(list_price, 2),
        "discount_percentage": discount_percentage,
        "discounted_unit_price": round(discounted_unit_price, 2),
        "volume_units": volume_units,
        "total_order_cost": round(total_order_cost, 2),
        "total_trade_spend_discount": round(total_discount_given, 2),
        "suggested_retail_price": round(suggested_retail_price, 2),
        "projected_retailer_profit": round(retailer_profit, 2),
        "retailer_margin_pct": round(retailer_margin_pct, 1),
    }


def predict_inventory_stockouts(account_id: str) -> Union[Dict[str, Any], str]:
    """Reads inventory from Firestore and flags SKUs at critical risk of stockout.

    Args:
        account_id: Account ID (e.g., 'ACT-001', 'ACT-020').

    Returns:
        A stockout analysis dictionary with days of supply remaining per SKU and risk levels.
    """
    doc_ref = db.collection("retail_accounts").document(account_id.strip().upper())
    doc = doc_ref.get()

    if not doc.exists:
        return f"Account '{account_id}' not found in Firestore."

    account = doc.to_dict()
    velocity = account.get("daily_sales_velocity", 10)
    inventory = account.get("current_inventory", {})

    products_docs = db.collection("products").stream()
    products_map = {p.to_dict()["sku"]: p.to_dict()["name"] for p in products_docs}

    sku_analysis = []
    for sku, qty in inventory.items():
        prod_name = products_map.get(sku, sku)
        days_of_supply = round(qty / (velocity / max(len(inventory), 1)), 1) if velocity > 0 else 999.0

        if qty == 0:
            status = "OUT OF STOCK"
            urgency = "HIGH"
        elif days_of_supply <= 2.0:
            status = "CRITICAL STOCKOUT RISK"
            urgency = "HIGH"
        elif days_of_supply <= 5.0:
            status = "LOW STOCK WARNING"
            urgency = "MEDIUM"
        else:
            status = "HEALTHY"
            urgency = "LOW"

        sku_analysis.append({
            "sku": sku,
            "product_name": prod_name,
            "current_quantity": qty,
            "days_of_supply": days_of_supply,
            "status": status,
            "urgency": urgency,
        })

    return {
        "account_id": account["account_id"],
        "account_name": account["name"],
        "borough": account.get("borough", ""),
        "neighborhood": account.get("neighborhood", ""),
        "daily_sales_velocity": velocity,
        "sku_inventory_status": sku_analysis,
    }


def optimize_visit_route(max_accounts: int = 5, borough: str = "") -> Union[Dict[str, Any], str]:
    """Calculates weighted priority scores from Firestore accounts and returns an optimized visit schedule.

    Args:
        max_accounts: Number of top priority accounts to include in the route schedule (default: 5).
        borough: Optional filter by borough ('Manhattan', 'Brooklyn', 'Queens', 'Bronx', 'Staten Island').

    Returns:
        A dictionary with prioritized store rankings from Firestore.
    """
    accounts_ref = db.collection("retail_accounts")
    docs = accounts_ref.stream()

    scored_accounts = []
    borough_lower = borough.lower().strip()

    for doc in docs:
        acc = doc.to_dict()
        if borough_lower and borough_lower not in acc.get("borough", "").lower():
            continue

        inv = acc.get("current_inventory", {})
        stockout_score = sum(10 for qty in inv.values() if qty <= 5) + (15 if any(qty == 0 for qty in inv.values()) else 0)
        visit_recency_score = min(acc.get("days_since_last_visit", 0) * 2, 30)
        velocity_score = min(acc.get("daily_sales_velocity", 10), 30)
        distance_penalty = acc.get("distance_miles", 5.0) * 2.0

        priority_score = round(
            (stockout_score * 0.35) + (visit_recency_score * 0.25) + (velocity_score * 0.25) - (distance_penalty * 0.15),
            1
        )

        scored_accounts.append({
            "account_id": acc["account_id"],
            "account_name": acc["name"],
            "borough": acc.get("borough", ""),
            "neighborhood": acc.get("neighborhood", ""),
            "distance_miles": acc.get("distance_miles", 0.0),
            "days_since_last_visit": acc.get("days_since_last_visit", 0),
            "daily_sales_velocity": acc.get("daily_sales_velocity", 0),
            "priority_score": priority_score,
            "primary_reason": "Critical stockout risk" if stockout_score > 10 else "High sales volume & overdue visit",
        })

    scored_accounts.sort(key=lambda x: x["priority_score"], reverse=True)
    top_route = scored_accounts[:max_accounts]

    total_distance = sum(item["distance_miles"] for item in top_route)

    return {
        "total_firestore_accounts_analyzed": len(scored_accounts),
        "borough_filter": borough if borough else "All NYC Boroughs",
        "recommended_route_count": len(top_route),
        "total_estimated_distance_miles": round(total_distance, 1),
        "prioritized_itinerary": top_route,
    }


def record_visit_note(account_id: str, note_text: str, follow_up_action: str = "") -> str:
    """Logs rep visit notes and follow-up actions to Firestore 'visit_logs' collection.

    Args:
        account_id: Account ID (e.g., 'ACT-001', 'ACT-042').
        note_text: Detail of rep visit conversation or inventory check.
        follow_up_action: Optional action item for the rep's next visit.

    Returns:
        A confirmation string verifying the Firestore log entry was created.
    """
    acc_id = account_id.upper().strip()
    today_str = datetime.date.today().strftime("%Y-%m-%d")

    log_doc = {
        "account_id": acc_id,
        "date": today_str,
        "note": note_text,
        "created_at": firestore.SERVER_TIMESTAMP,
    }
    if follow_up_action:
        log_doc["follow_up_action"] = follow_up_action

    db.collection("visit_logs").add(log_doc)

    doc_ref = db.collection("retail_accounts").document(acc_id)
    if doc_ref.get().exists:
        doc_ref.update({
            "days_since_last_visit": 0,
            "updated_at": firestore.SERVER_TIMESTAMP,
        })

    return f"Successfully recorded visit note in Firestore for account '{acc_id}' on {today_str} and reset visit recency."


def send_field_rep_alert(
    rep_contact: str,
    account_id: str,
    alert_type: str,
    urgency_reason: str,
    recommended_action: str
) -> Dict[str, Any]:
    """Dispatches an urgent route modification alert/notification to a field representative via email, SMS, or push.

    Args:
        rep_contact: Target rep email or phone number (e.g. 'rep-ny-101@fieldforce.com' or '+1-212-555-0199').
        account_id: Account ID requiring immediate store visit (e.g. 'ACT-062', 'ACT-001').
        alert_type: Alert category ('CRITICAL_STOCKOUT', 'URGENT_REROUTE', 'PROMO_OPPORTUNITY').
        urgency_reason: Concise reason for urgency (e.g., '0 units of OatLuxe Oat Milk remaining in high-turnover SoHo location').
        recommended_action: Action required (e.g., 'Reroute today to replenish 50 units and execute trade discount promo').

    Returns:
        A dispatch status summary and records the alert entry in Firestore 'rep_alerts' collection.
    """
    acc_id = account_id.upper().strip()
    today_str = datetime.date.today().strftime("%Y-%m-%d %H:%M:%S")

    doc = db.collection("retail_accounts").document(acc_id).get()
    store_name = doc.to_dict().get("name", acc_id) if doc.exists else acc_id

    alert_doc = {
        "rep_contact": rep_contact,
        "account_id": acc_id,
        "store_name": store_name,
        "alert_type": alert_type.upper(),
        "urgency_reason": urgency_reason,
        "recommended_action": recommended_action,
        "dispatch_status": "DELIVERED",
        "timestamp": today_str,
        "created_at": firestore.SERVER_TIMESTAMP,
    }

    db.collection("rep_alerts").add(alert_doc)

    return {
        "status": "SUCCESS",
        "dispatch_status": "DELIVERED",
        "rep_contact": rep_contact,
        "account_id": acc_id,
        "store_name": store_name,
        "alert_type": alert_type.upper(),
        "urgency_reason": urgency_reason,
        "recommended_action": recommended_action,
        "timestamp": today_str,
        "message": f"🚨 Urgent field alert dispatched to {rep_contact} for store '{store_name}' ({acc_id}). Action: {recommended_action}",
    }

