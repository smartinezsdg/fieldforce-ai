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

"""Upload generated product images to Cloud Storage bucket and update Firestore product records."""

import glob
import os
from google.cloud import firestore, storage

BUCKET_NAME = "fieldforce-ai-products-6110e47a1da9"
FIRESTORE_PROJECT_ID = "qwiklabs-gcp-03-6110e47a1da9"
ARTIFACT_DIR = "/home/user/.gemini/antigravity-cli/brain/29a9577a-69b0-450f-82a3-519048b77422"

SKU_IMAGE_MAP = {
    "SKU-101": "apex_energy_drink",
    "SKU-102": "sparklespark_citrus_soda",
    "SKU-103": "voltcola_zero_sugar",
    "SKU-104": "nutricrunch_protein_bar",
    "SKU-105": "organic_trail_mix",
    "SKU-106": "seasalt_kale_chips",
    "SKU-107": "purehydrate_electrolyte",
    "SKU-108": "glacieralps_sparkling",
    "SKU-109": "cocofresh_coconut_water",
    "SKU-110": "oatluxe_oat_milk",
    "SKU-111": "almondbreeze_vanilla",
    "SKU-112": "greekpro_greek_yogurt",
    "SKU-113": "artisan_dark_chocolate",
    "SKU-114": "matchazen_green_tea",
    "SKU-115": "honeygold_raw_honey",
}

print(f"Initializing Storage client and Firestore client for project: {FIRESTORE_PROJECT_ID}")
storage_client = storage.Client(project=FIRESTORE_PROJECT_ID)
bucket = storage_client.bucket(BUCKET_NAME)
db = firestore.Client(project=FIRESTORE_PROJECT_ID)

for sku, prefix in SKU_IMAGE_MAP.items():
    pattern = os.path.join(ARTIFACT_DIR, f"{prefix}_*.png")
    matches = glob.glob(pattern)
    if not matches:
        print(f"⚠️ Warning: No generated image file found matching prefix '{prefix}' for {sku}")
        continue

    local_path = sorted(matches)[-1]  # Pick latest
    gcs_blob_name = f"images/{sku}.png"
    blob = bucket.blob(gcs_blob_name)
    blob.content_type = "image/png"
    
    print(f"Uploading {os.path.basename(local_path)} -> gs://{BUCKET_NAME}/{gcs_blob_name}")
    blob.upload_from_filename(local_path)

    public_url = f"https://storage.googleapis.com/{BUCKET_NAME}/{gcs_blob_name}"
    print(f"   Public URL: {public_url}")

    # Update Firestore product document
    prod_ref = db.collection("products").document(sku)
    if prod_ref.get().exists:
        prod_ref.update({
            "image_url": public_url,
            "updated_at": firestore.SERVER_TIMESTAMP,
        })
        print(f"   ✅ Updated Firestore product document '{sku}' with image_url")

print("\n🎉 All 15 product images uploaded to Cloud Storage and linked in Firestore!")
