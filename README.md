# Purchase Order Email Automation Agent (Prototype)

A domain-driven prototype for generating **draft-only** PO follow-up and delivery-reminder emails from overdue/upcoming purchase order schedules. Built as an independent procurement-AI reference project (synthetic data only; human approval required before sending).

## What a Recruiter Sees
- **Input:** Sample PO tracker CSV (`data/sample_pos.csv`) with delivery dates, status, and vendor contacts.
- **Logic:** Filters overdue or soon-due POs and drafts tailored follow-up messages (runs offline in demo mode; optional Gemini API hook for polished phrasing).
- **Output:** Console/Markdown draft queue ready for buyer review.

## Quickstart
```bash
pip install -r requirements.txt
python src/draft_po_reminders.py
```

## Scope & Data Disclaimer
- Uses **synthetic/anonymized sample data**—no Vedanta Limited, Redelux Energy, or third-party confidential records.
- Defaults to **drafting only** (no automated external email dispatch).