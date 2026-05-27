# Linear Workshop Sandbox Setup

Create this sprint in **your** Linear workspace before the session. Attendees watch your screen in the 60-minute format; they can replicate later on their org.

## 1. Team and cycle

1. **Team:** Ensure a team named `Frontend` exists (or note your team name and update prompts).
2. **Cycle:** Create or use the **current active cycle** named `Workshop Sprint` (dates: current week).

## 2. Issues to create (copy titles exactly)

| ID (suggested) | Title | Estimate | Labels | Description snippet |
|----------------|-------|----------|--------|---------------------|
| WKT-104 | Add tooltip to checkout button | 1 point | `Frontend` | Add `title` tooltip on `#checkout-submit` in legacy checkout. **Maps to `src/legacy/CheckoutForm.tsx` (~1900 lines).** |
| WKT-102 | Update settings copy | 2 points | `Frontend` | Copy changes in `src/features/settings/SettingsCopy.tsx`. Nearly done. |
| WKT-103 | Fix login redirect | 3 points | `Frontend` | `returnTo` handling in `src/features/auth/LoginRedirect.tsx`. In progress. |
| WKT-105 | Reports tab performance | 5 points | `Frontend` | Large dataset in `src/features/reports/ReportsTab.tsx`. Perf review. |
| WKT-106 | Add webhook settings UI | 3 points | `Frontend` | New settings panel; no code yet — medium risk. |
| WKT-107 | Dark mode toggle in header | 2 points | `Frontend` | Small UI; low code coupling. |
| WKT-108 | Billing invoice export | 5 points | `Frontend` | Backend dependency — may slip sprint. |

**Aha ticket:** WKT-104 — looks like 1 point in Linear; codebase shows legacy monolith.

## 3. Assignment

- Assign all issues to the **Frontend** team (or label `Frontend`).
- Move all into the **active cycle** `Workshop Sprint`.
- Set WKT-104 status to **In Progress** (optional — reinforces risk narrative).

## 4. Link issues to repo (for your narrative)

In each Linear issue description, add:

```
Workshop repo paths:
- WKT-104 → src/legacy/CheckoutForm.tsx
- WKT-102 → src/features/settings/SettingsCopy.tsx
- WKT-103 → src/features/auth/LoginRedirect.tsx
- WKT-105 → src/features/reports/ReportsTab.tsx
```

## 5. Cursor MCP

1. Cursor → **Settings → MCP** → add **Linear** → complete OAuth.
2. Confirm Linear shows **connected** (green) before the session.
3. Troubleshooting: `rm -rf ~/.mcp-auth` and reconnect ([Linear MCP docs](https://linear.app/docs/mcp)).

Install deeplink:

```
cursor://anysphere.cursor-deeplink/mcp/install?name=Linear&config=eyJ1cmwiOiJodHRwczovL21jcC5saW5lYXIuYXBwL21jcCJ9
```

## 6. Facilitator git history (optional)

Recent commits help the “last 3 days” prompt. On your machine, from the repo root:

```bash
bash scripts/setup_git_history.sh
```

## 7. Verification checklist (day before)

- [ ] 6–8 Frontend issues in active cycle
- [ ] WKT-104 is 1 point and In Progress
- [ ] Linear MCP connected in Cursor
- [ ] Dry-run sprint risk prompt returns `CheckoutForm.tsx` as top risk
