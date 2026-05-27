# PM Cursor Workshop — Slide Deck (5 slides)

Copy each slide into Google Slides, Keynote, or Pitch. Speaker notes are below the `---` for each slide.

---

## Slide 1: Data Drop & Rule

**Title:** From Slack noise to roadmap signal

**On slide:**

```
Slack #sales-feedback (🗣️ emoji)
        ↓  Zapier / Make (one-time setup)
Google Sheet → export feedback.csv
        ↓  drop into Cursor project
.cursor/rules/voc-synthesis.mdc
        ↓  Chat: "Analyze Feedback"
Board-ready theme table (3–5 themes)
```

**Speaker notes:** PMs don’t build APIs on day one. They own the **drop** (CSV) and the **rule** (repeatable prompt). GTM keeps using Slack; Product gets synthesis in Cursor.

---

## Slide 2: Case 1 — Before / After

**Title:** Voice of Customer Synthesis

| Before | After |
|--------|--------|
| 250 scattered messages | 3–5 macro themes |
| Anecdote from loudest AE | Sentiment score + pain point |
| Opinion in roadmap review | Recommendation column |

**Screenshot placeholder:** Paste dry-run output from `workshop-materials/DRY_RUN_RESULTS.md` (Case 1 table).

**Speaker notes:** Aha line: *“500 messages → one table in under a minute, every Monday.”*

---

## Slide 3: MCP — Eyes on Linear

**Title:** Case 2 — Sprint Predictor

```
You (PM) ──prompt──► Cursor Agent
                         ├── Linear MCP → live sprint board
                         └── @Codebase → files, size, churn
                              ↓
                    Top 2 at-risk tickets + PM action
```

**Speaker notes:** MCP = standardized tools for the AI. No copy-paste from Jira/Linear into chat.

---

## Slide 4: Case 2 — Risk Output

**Title:** Tuesday interception, not Friday surprise

**On slide (example — align with your dry-run):**

| Ticket | Board says | Codebase says | PM action |
|--------|------------|---------------|-----------|
| WKT-104 Add tooltip | 1 pt, almost done | `CheckoutForm.tsx` ~1900 lines | Split ticket; senior pairing |
| WKT-105 Reports perf | 5 pts, in progress | Large table render path | Descope filter scope |

**Screenshot placeholder:** Agent output from your Linear dry-run.

**Speaker notes:** *“Jira said small; the repo said legacy monolith.”*

---

## Slide 5: Your promotion story

**Title:** Operational powerhouse PM

**Case 1 — Authority on pain**

> When the CEO asks why X not Y, point to `feedback.csv` + last synthesis — not opinion.

**Case 2 — Proactive scope**

> Cross-reference **status in Linear** with **complexity in repo**; descope before dev is stuck.

**QR / link:** Repo README + `workshop-materials/PROMPTS.md`

---

## Appendix slide (optional, not counted in 5)

**Jira MCP take-home:** `@atlassian/mcp-atlassian` + API token — see `PROMPTS.md`.
