# PO Email Automation Agent (Draft-Only Prototype)

A lightweight, **human-in-the-loop** procurement prototype that reads an open Purchase Order (PO) tracker, flags orders that are overdue or due soon, and generates draft follow-up emails for buyer review.

> **Important:** All data in this repository is **synthetic demo data**. No emails are ever sent automatically—a buyer must review and approve every draft.

## Status: v0.1 — Implemented vs. Planned

**Implemented (Working Today)**
- Offline, rule-based Python draft generator (`src/draft_po_reminders.py`)
- Zero-dependency default mode (runs out of the box with no API keys)
- Optional **Gemini API drafting mode** (auto-used only if `GEMINI_API_KEY` is set)
- Edge-case handling for closed POs, partial deliveries, and missing vendor emails
- Realistic synthetic PO dataset (`data/sample_pos.csv`)
- Basic automated test suite (`tests/test_drafts.py`)
- Companion no-code guide for Zapier & Gemini Gems (`docs/workflow-zapier-and-gems.md`)

**Planned / Out of Scope for v0.1**
- Live SAP ERP / Oracle / Google Sheets connector
- Direct Gmail/Outlook draft creation via OAuth
- Automated scheduling & audit logging database

## How to Run (Zero API Keys Required)

```bash
python3 src/draft_po_reminders.py