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

"""Seed script to populate Google Cloud Firestore with retail accounts, products, and visit logs."""

import datetime
from google.cloud import firestore
from app.mock_db import ACCOUNTS, PRODUCTS, VISIT_NOTES

# HARDCODED PROJECT ID - DO NOT USE os.getenv("GOOGLE_CLOUD_PROJECT") or google.auth.default()
# On Agent Engine / Agent Platform, GOOGLE_CLOUD_PROJECT returns the project NUMBER (e.g. 294789532357),
# which causes `NotFound: The database (default) does not exist`.
FIRESTORE_PROJECT_ID = "qwiklabs-gcp-03-6110e47a1da9"

print(f"Initializing Firestore client with hardcoded project ID: {FIRESTORE_PROJECT_ID}")
db = firestore.Client(project=FIRESTORE_PROJECT_ID)

# 1. Seed Products Collection
print("Seeding 'products' collection...")
products_ref = db.collection("products")
for prod in PRODUCTS:
    doc_ref = products_ref.document(prod["sku"])
    doc_ref.set(prod)
print(f"Seeded {len(PRODUCTS)} products.")

# 2. Seed Retail Accounts Collection
print("Seeding 'retail_accounts' collection...")
accounts_ref = db.collection("retail_accounts")
for acc in ACCOUNTS:
    doc_ref = accounts_ref.document(acc["account_id"])
    doc_data = dict(acc)
    doc_data["updated_at"] = firestore.SERVER_TIMESTAMP
    doc_ref.set(doc_data)
print(f"Seeded {len(ACCOUNTS)} retail accounts.")

# 3. Seed Visit Logs Collection
print("Seeding 'visit_logs' collection...")
logs_ref = db.collection("visit_logs")
count = 0
for acc_id, notes in VISIT_NOTES.items():
    for note in notes:
        log_doc = {
            "account_id": acc_id,
            "date": note.get("date", datetime.date.today().strftime("%Y-%m-%d")),
            "note": note.get("note", ""),
            "created_at": firestore.SERVER_TIMESTAMP,
        }
        if "follow_up_action" in note:
            log_doc["follow_up_action"] = note["follow_up_action"]
        logs_ref.add(log_doc)
        count += 1

print(f"Seeded {count} visit logs.")
print("✅ Firestore seeding completed successfully!")
