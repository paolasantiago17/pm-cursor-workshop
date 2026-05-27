# Live IRL Demo: Customer Voice → Sheet → Cursor Analysis

**Goal:** In the room, someone submits “customer voice” → a row **appears in Google Sheets** → Cursor **refreshes and analyzes** so the table updates in front of everyone.

**Honest constraint:** Cursor does not watch Google Sheets in the background. The chain is:

```
Customer voice → Sheet (automatic via Zap) → Cursor pull + analyze (one Agent prompt, ~30 sec)
```

That still feels “live” if you **split-screen Sheet + Cursor** and narrate: *“The sheet is the system of record; Cursor is the brain that runs every Tuesday—or on demand after new feedback.”*

---

## Recommended IRL setup (most reliable in a room)

Use **Google Form → Sheet** for the “customer voice” moment (works on conference Wi‑Fi). Use **Slack** as optional Act 2 if your Zap is tested.

| Step | What the audience sees | Who acts |
|------|------------------------|----------|
| 1 | Form: “Submit customer feedback” | Volunteer or you |
| 2 | Sheet tab: new row with timestamp | Automatic (Form) |
| 3 | Cursor Agent: table of themes updates | You (one prompt) |

Slack path is identical after step 2 if Zap is: **Slack message → append Sheet row**.

---

## A. One-time plumbing (do this before the workshop)

### 1. Google Sheet — “Product Feedback Log”

Create a sheet with **exact headers** (row 1):

| A | B | C | D |
|---|---|---|---|
| timestamp | source | author | message |

Share link: keep open in browser for the demo.

**Sheet ID:** copy from URL  
`https://docs.google.com/spreadsheets/d/SHEET_ID_HERE/edit`

### 2. Google Form (customer voice simulator)

- Question 1: **Your name** (short text) → maps to `author`
- Question 2: **What happened?** (paragraph) → maps to `message`
- Form settings → **Store responses in** → same spreadsheet (new tab “Form Responses” is OK)

**Zap or script merge:** For simplicity, point Form to the **same tab** as `feedback` or add a Zap: **New Form Response → Append row** to `feedback` tab with:

| timestamp | source | author | message |
| now | Form | {name} | {feedback} |

### 3. Zapier Zap #1 — Slack (optional, for “GTM channel” story)

- **Trigger:** New Message in Channel `#pm-workshop-voc` (create a **public test channel**)
- **Filter:** Text contains `🗣️` OR any message (looser for demo)
- **Action:** Google Sheets — **Create Spreadsheet Row**
  - Spreadsheet: Product Feedback Log
  - timestamp → `{{created_at}}` or Zapier “now”
  - source → `Slack`
  - author → `{{user_name}}`
  - message → `{{text}}`

Turn Zap **ON**. Test once: post in Slack → row appears in &lt;15 sec.

### 4. Zapier MCP in Cursor (for pull + analyze)

Cursor → **Settings → MCP → Zapier** → authenticate.

In [Zapier MCP tool config](https://zapier.com), add at minimum:

- **Google Sheets:** Get Data Range (or Lookup Row)
- **Slack:** Find Message (optional, for Slack-only demos)

Reload Cursor window after adding tools.

### 5. Project rule addition (optional trigger phrase)

Add to `.cursor/rules/voc-synthesis.mdc` body:

```markdown
When I say "Live VoC" or "Refresh feedback":
1) Use Zapier Google Sheets tools to read all rows from spreadsheet ID PASTE_SHEET_ID tab "feedback" (or your tab name).
2) Merge into feedback.csv (same columns). Dedupe identical message+timestamp.
3) Then run Analyze Feedback as defined above.
```

Replace `PASTE_SHEET_ID` with your real ID.

---

## B. 5-minute IRL demo script (facilitator)

**Layout:** Monitor 1 = Google Sheet (full screen or top half). Monitor 2 = Cursor Agent.

### Beat 1 — “Customer voice” (30 sec)

> “A customer—or our AE in Slack—just sent this in.”

- **Option A:** Volunteer submits the Google Form with something spicy, e.g.  
  *“Checkout spinner never stops on iPhone — lost the deal.”*
- **Option B:** You post in `#pm-workshop-voc`:  
  `🗣️ Enterprise prospect: checkout broken on mobile Safari`

**Point at the sheet** when the new row lands (refresh if needed).

### Beat 2 — “System of record” (15 sec)

> “We don’t copy-paste into Cursor. The sheet is the log. Zapier/Sales/CS feed it all week.”

Show columns: `timestamp`, `source`, `author`, `message`.

### Beat 3 — “Cursor brain” (60–90 sec)

Open **Agent** (`Cmd+I`). Paste (fill in your sheet ID):

```
Live VoC
```

Or the full prompt:

```
Use Zapier Google Sheets tools to read all data rows from spreadsheet
[SHEET_ID] (tab: feedback). Update feedback.csv in this project with
columns timestamp, source, author, message. Dedupe rows already in the CSV.

Then Analyze Feedback: cluster into 3-5 themes with sentiment, pain point,
and roadmap recommendation as a markdown table.

Call out whether the newest row (checkout/mobile) changed any theme or sentiment.
```

**Audience sees:** `feedback.csv` update in editor (optional) + **new/updated themes table** in chat.

### Beat 4 — Aha line (10 sec)

> “Voice hit the sheet in seconds. Analysis in under a minute. Every Tuesday is: new rows → Live VoC → board table.”

---

## C. Making it feel “automatic” without lying

You have three honesty levels:

| Level | What you say | Setup |
|-------|----------------|-------|
| **Best for IRL** | “Sheet updates live; Cursor pulls on demand with one phrase.” | Form/Slack → Sheet + `Live VoC` prompt |
| **Tuesday ops** | “Scheduled Zap exports or I run Live VoC every Tuesday.” | Schedule Zap Mon night OR calendar reminder |
| **Fully unattended** | “Zap runs 24/7 into Sheet; scheduled job refreshes CSV.” | Zap + Schedule + optional script—not Cursor alone |

Do **not** promise Cursor watches the sheet while closed unless you’ve built an external scheduler calling an API.

---

## D. Troubleshooting in the room

| Failure | Backup |
|---------|--------|
| Zap doesn’t fire | Type the same row **manually** into Sheet: “Zap is slow—imagine this was automatic” |
| Zapier MCP auth red | Pre-export Sheet → CSV before session; run `Analyze Feedback` only |
| Agent slow | Pre-run `Live VoC` once; replay Sheet row + show cached table |
| Form Wi‑Fi dead | Pre-seed 3 rows; “replay” by reading the last row aloud |

**Pre-flight:** 30 min before, submit one Form response and one Slack message; confirm both hit the sheet.

---

## E. Optional: second monitor “customer” slide

Put on screen for volunteer:

**Sample customer voices (pick one):**

1. “Pay button spins forever on mobile — we look offline.”
2. “Onboarding skipped SSO — support call took an hour.”
3. “Need Salesforce sync or we won’t renew.”

---

## F. How this maps to your workshop cases

| Case | IRL demo role |
|------|----------------|
| **Case 1 VoC** | Form/Slack → Sheet → `Live VoC` / `Analyze Feedback` |
| **Case 2 Linear** | Unchanged (separate segment) |
| **Zapier plugin** | Powers Sheet **read** inside Cursor; Zap still powers Sheet **write** from Slack |

---

## G. Checklist (day of)

- [ ] Sheet open in browser, sorted by timestamp desc
- [ ] Form link in QR or slide
- [ ] `#pm-workshop-voc` Zap tested today
- [ ] Zapier MCP green in Cursor
- [ ] `SHEET_ID` in rule or prompt
- [ ] `feedback.csv` exists in repo (merge will append)
- [ ] Backup: static CSV + `Analyze Feedback` only
