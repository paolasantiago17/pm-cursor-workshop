# Import workshop issues into Linear (Jira CSV)

## File to import

**[`jira-import-workshop-sprint.csv`](jira-import-workshop-sprint.csv)**

### Required by Linear importer

| Column | Workshop value |
|--------|----------------|
| **Issue id** | Numeric Jira id (e.g. `10401`) |
| **Issue key** | `WKT-102` … `WKT-108` |
| **Summary** | Issue title |
| **Description** | Markdown + repo paths |
| **Status** | `In Progress` or `To Do` |
| **Project key** | `WKT` |
| **Project name** | `Workshop Frontend` |
| **Creator** | `paola@psproductperson.com` (change to your email) |
| **Created** | `2026-05-12 09:00:00` |
| **Updated** | `2026-05-19 14:30:00` |

### Also included

| Column | Workshop value |
|--------|----------------|
| **URL** | Fake Jira links |
| **Priority** | Low / Medium / High |
| **Issue Type** | `Story` → label |
| **Release** | `Workshop Sprint` → label |

## Import steps (Linear)

1. Linear → your **team** (Frontend or engineering team)
2. Use **Import** → **Jira** (in-product importer preferred over CLI if offered)
3. Upload **`jira-import-workshop-sprint.csv`**
4. Map columns if Linear asks (names should match exactly)

## After import (manual — not in CSV)

The Jira CSV format does **not** import story points or cycle. Do this in Linear UI:

| Task | What to do |
|------|------------|
| **Cycle** | Move all 7 issues into active cycle **Workshop Sprint** |
| **Estimates** | Set points: tooltip **1**, settings **2**, redirect **3**, webhook **3**, dark mode **2**, reports **5**, billing **5** |
| **Label** | Add label **`Frontend`** to each (Issue Type only adds `Story`) |
| **Aha ticket** | **WKT-104** / “Add tooltip…” → status **In Progress** |
| **Team** | Assign to your frontend team |

## Issue list (7 rows)

| Issue key | Summary | Points | Priority |
|-----------|---------|--------|----------|
| WKT-104 | Add tooltip to checkout button | **1** | Low |
| WKT-102 | Update settings copy | 2 | Low |
| WKT-103 | Fix login redirect | 3 | Medium |
| WKT-105 | Reports tab performance | 5 | High |
| WKT-106 | Add webhook settings UI | 3 | Medium |
| WKT-107 | Dark mode toggle in header | 2 | Low |
| WKT-108 | Billing invoice export | 5 | High |

## Demo anchor

**WKT-104** must link narratively to `src/legacy/CheckoutForm.tsx` (~1900 lines) in the Cursor Case 2 prompt.

## Customize URLs

Replace `acme-corp` in the CSV **URL** column with your company slug, or leave as-is (links are for demo backlinks only).

## Troubleshooting

| Problem | Fix |
|---------|-----|
| CLI says deprecated | Use Linear **Settings → Import → Jira** in the app |
| Description formatting odd | Descriptions are markdown; edit in Linear after import |
| No estimates | Set points manually (table above) |
| Wrong team | Import into correct team workspace first |
