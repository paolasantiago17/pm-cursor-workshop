# PM Cursor Workshop — Cheat Sheet (1 page)

## Keyboard shortcuts

| Action | Mac | Windows/Linux |
|--------|-----|-----------------|
| Chat | `Cmd+L` | `Ctrl+L` |
| Agent / Composer | `Cmd+I` | `Ctrl+I` |
| MCP settings | Cursor Settings → Features → MCP | same |

## Case 1: VoC (no API keys)

1. Open workshop folder in Cursor
2. Rule lives at `.cursor/rules/voc-synthesis.mdc`
3. Chat → type: **`Analyze Feedback`**
4. Optional: `@feedback.csv` if the model needs a nudge

## Case 2: Sprint risk (Linear MCP)

1. Install Linear MCP (OAuth once)
2. Agent → paste prompt from `PROMPTS.md`
3. Expect top risk: **WKT-104** → `src/legacy/CheckoutForm.tsx`

## Ingestion (outside Cursor)

**Zapier recipe (screenshot in deck):**

- **Trigger:** New message in Slack channel `#sales-feedback`
- **Filter:** Message contains `🗣️` (or reaction added)
- **Action:** Append row to Google Sheet (columns: timestamp, user, text, channel)
- **Weekly:** File → Download → `feedback.csv` → drop in project root

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Rule ignored | New chat; confirm `.cursor/rules/*.mdc` |
| Thin analysis | “Re-read full CSV; do not sample” |
| Linear MCP red | Re-auth; `rm -rf ~/.mcp-auth` |
| Wrong team name | Edit “Frontend” in prompt |

## Links

- Linear MCP install: `cursor://anysphere.cursor-deeplink/mcp/install?name=Linear&config=eyJ1cmwiOiJodHRwczovL21jcC5saW5lYXIuYXBwL21jcCJ9`
- Linear sandbox setup: `workshop-materials/LINEAR_SANDBOX.md`
