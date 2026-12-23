import csv
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "sample_pos.csv"


def build_draft(row: dict) -> str:
    days = int(row["days_until_due"])
    urgency = "OVERDUE" if days < 0 else "DUE SOON"
    return (
        f"[{urgency} DRAFT] To: {row['vendor_email']} | PO: {row['po_number']}\n"
        f"Subject: Delivery Check-In – {row['po_number']} ({row['item_description']})\n"
        f"Hi {row['vendor_name']} Team,\n"
        f"Requesting a status and dispatch confirmation for {row['item_description']} "
        f"(expected {row['expected_delivery']}, status: {row['status']}).\n"
        f"Regards,\nProcurement Review Queue (Human approval required)\n"
    )


def main() -> None:
    with DATA_PATH.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    actionable = [r for r in rows if int(r["days_until_due"]) <= 7]
    print(f"Found {len(actionable)} PO(s) requiring buyer review:\n")
    for row in actionable:
        print(build_draft(row))
        print("-" * 60)


if __name__ == "__main__":
    main()