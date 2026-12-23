import csv
import json
import os
import urllib.error
import urllib.request
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sample_pos.csv"
DUE_SOON_DAYS = 7
SKIP_STATUSES = {"delivered", "closed", "cancelled"}


def filter_actionable_pos(rows: list[dict]) -> list[dict]:
    """Return POs that are not closed/delivered and are overdue or due soon."""
    actionable = []
    for row in rows:
        status = row.get("status", "").strip().lower()
        if status in SKIP_STATUSES:
            continue
        days = int(row["days_until_due"])
        if days <= DUE_SOON_DAYS:
            actionable.append(row)
    return actionable


def build_offline_draft(row: dict) -> str:
    """Rule-based draft generator (default, zero external dependencies)."""
    days = int(row["days_until_due"])
    urgency = "OVERDUE" if days < 0 else "DUE SOON"
    email = row.get("vendor_email", "").strip()
    recipient = email if email else "MISSING EMAIL - UPDATE VENDOR MASTER"

    return (
        f"[{urgency} DRAFT] To: {recipient} | PO: {row['po_number']}\n"
        f"Subject: Delivery Check-In - {row['po_number']} ({row['item_description']})\n"
        f"Hi {row['vendor_name']} Team,\n"
        f"Requesting a status and dispatch confirmation for {row['item_description']} "
        f"(expected {row['expected_delivery']}, status: {row['status']}).\n"
        f"Regards,\nProcurement Review Queue (Human approval required)\n"
    )


def build_gemini_draft(row: dict, api_key: str) -> str:
    """Optional Gemini API draft generator; falls back cleanly on error."""
    prompt = (
        "Write a concise, professional procurement follow-up email (max 90 words). "
        "Keep a firm but collaborative tone. Do not invent dates or tracking numbers.\n"
        f"PO: {row['po_number']}\n"
        f"Vendor: {row['vendor_name']}\n"
        f"Item: {row['item_description']}\n"
        f"Expected Delivery: {row['expected_delivery']}\n"
        f"Days Until Due: {row['days_until_due']}\n"
        f"Status: {row['status']}\n"
        "End with: Regards,\nProcurement Review Queue (Human approval required)"
    )

    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash:generateContent?key={api_key}"
    )
    payload = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload, headers={"Content-Type": "application/json"}, method="POST"
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            text = data["candidates"][0]["content"]["parts"][0]["text"].strip()
            email = row.get("vendor_email", "").strip()
            recipient = email if email else "MISSING EMAIL - UPDATE VENDOR MASTER"
            return f"[GEMINI DRAFT] To: {recipient} | PO: {row['po_number']}\n{text}\n"
    except (urllib.error.URLError, KeyError, IndexError, TimeoutError):
        return build_offline_draft(row)


def main() -> None:
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    mode = "Gemini API" if api_key else "Offline Rule-Based"

    with DATA_PATH.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    actionable = filter_actionable_pos(rows)
    print(f"Mode: {mode} | Found {len(actionable)} PO(s) requiring buyer review:\n")

    for row in actionable:
        draft = build_gemini_draft(row, api_key) if api_key else build_offline_draft(row)
        print(draft)
        print("-" * 60)


if __name__ == "__main__":
    main()