import unittest
from src.draft_po_reminders import build_offline_draft, filter_actionable_pos


class TestPODrafts(unittest.TestCase):
    def test_filters_delivered_and_future_pos(self):
        rows = [
            {"po_number": "PO-1", "days_until_due": "-3", "status": "Open"},
            {"po_number": "PO-2", "days_until_due": "18", "status": "Open"},
            {"po_number": "PO-3", "days_until_due": "-5", "status": "Delivered"},
            {"po_number": "PO-4", "days_until_due": "2", "status": "Partially Delivered"},
        ]
        result = filter_actionable_pos(rows)
        self.assertEqual([r["po_number"] for r in result], ["PO-1", "PO-4"])

    def test_handles_missing_vendor_email(self):
        row = {
            "po_number": "PO-9",
            "vendor_name": "Demo Vendor",
            "vendor_email": "",
            "item_description": "Test Cables",
            "expected_delivery": "2026-12-21",
            "days_until_due": "-2",
            "status": "Open",
        }
        draft = build_offline_draft(row)
        self.assertIn("MISSING EMAIL - UPDATE VENDOR MASTER", draft)
        self.assertIn("[OVERDUE DRAFT]", draft)


if __name__ == "__main__":
    unittest.main()