# Zapier / Make — GTM Feedback Ingestion

Use this doc for the **Slide 1 screenshot** and attendee take-home. No live Zapier build in the 60-minute session.

## Zapier (recommended for slide)

### Step 1 — Trigger

- App: **Slack**
- Event: **New Message Posted to Channel**
- Channel: `#sales-feedback` (or your GTM channel)

### Step 2 — Filter

- Only continue if: **Text** contains `🗣️`  
  *(Alternative: “New Reaction” with emoji 🗣️)*

### Step 3 — Action

- App: **Google Sheets**
- Event: **Create Spreadsheet Row**
- Spreadsheet: `Product Feedback Log`
- Columns:

| Column | Zapier field |
|--------|----------------|
| A timestamp | `{{message_ts}}` or `{{created_at}}` |
| B source | Static: `Slack` |
| C author | `{{user_name}}` |
| D message | `{{text}}` |

### Step 4 — Weekly export

1. Google Sheets → **File → Download → CSV**
2. Rename to `feedback.csv`
3. Copy into Cursor project root (replace or version by date)

## Make.com equivalent

- Module 1: Slack → Watch messages
- Module 2: Filter → Text contains `🗣️`
- Module 3: Google Sheets → Add a row

## ASCII diagram (for slides if no screenshot yet)

```
┌─────────────┐     ┌────────┐     ┌──────────────┐     ┌─────────────┐
│ Slack 🗣️   │────►│ Zapier │────►│ Google Sheet │────►│ feedback.csv│
│ #sales-     │     │ Filter │     │ append row   │     │ in Cursor   │
│  feedback   │     └────────┘     └──────────────┘     └─────────────┘
└─────────────┘
```

**Facilitator tip:** Take one screenshot of your Zap editor with Trigger + Filter + Sheets action visible; paste into Slide 1.
