# Companion No-Code Workflow: Zapier & Gemini Gems

This repository holds the Python prototype, while this guide documents how the exact same logic runs in **no-code tools** (Zapier and Gemini Gems) for non-engineering procurement teams.

## 1. Zapier Workflow (Trigger → Filter → Draft)

1. **Trigger — Google Sheets / Excel Online:**
   - *Event:* Schedule by Zapier (Every Monday–Friday at 9:00 AM) → Lookup rows in the open PO tracker sheet.
2. **Filter — Zapier Filter:**
   - Continue only if:
     - `status` **does not equal** `Delivered`, `Closed`, or `Cancelled`
     - `days_until_due` **less than or equal to** `7`
3. **Action — Create Email Draft (Gmail / Outlook):**
   - *Important:* Use **Create Draft** (never *Send Email*) to preserve human-in-the-loop review.
   - If `vendor_email` is empty, route a Slack/email alert to the buyer to update the vendor master instead of creating a broken draft.

## 2. Gemini Gem System Prompt (Interactive Buyer Assistant)

If a buyer prefers pasting rows directly into a saved Gemini Gem:

> You are a Procurement Follow-Up Assistant. When given PO rows (PO number, vendor name, item, expected delivery date, days until due, and status):
> 1. Skip any PO with status Delivered, Closed, or Cancelled, or due in more than 7 days.
> 2. Flag overdue POs (`days_until_due < 0`) as `[OVERDUE]` and others as `[DUE SOON]`.
> 3. If a vendor email is missing, flag `MISSING EMAIL - UPDATE VENDOR MASTER`.
> 4. Draft a concise, firm, polite follow-up email (under 90 words) requesting dispatch confirmation. Do not invent tracking numbers or dates.