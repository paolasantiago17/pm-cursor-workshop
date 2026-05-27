# Case 2 — Do This Now (Linear Sprint Predictor)

Follow in order. ~20 minutes total.

---

## Step 1 — Open the workshop repo in Cursor

**File → Open Folder** →

```
/Users/psproductperson/Github/pm-cursor-workshop
```

(Optional git history for “last 3 days” prompt):

```bash
cd /Users/psproductperson/Github/pm-cursor-workshop
bash scripts/setup_git_history.sh
```

---

## Step 2 — Connect Linear MCP (5 min)

**Linear is not in Marketplace.** Use one of these:

**Easiest:** This repo already has `.cursor/mcp.json`. Open this folder in Cursor, then:

1. **`Cmd + Shift + J`** → sidebar **Tools & MCP** (not `Cmd + ,`)
2. Find **linear** → turn ON → **Authenticate** / OAuth in browser
3. **`Cmd + Shift + P`** → **Reload Window**

**Full guide + fallbacks:** [`LINEAR_MCP_INSTALL.md`](LINEAR_MCP_INSTALL.md)

**Deeplink (browser):**

```
cursor://anysphere.cursor-deeplink/mcp/install?name=Linear&config=eyJ1cmwiOiJodHRwczovL21jcC5saW5lYXIuYXBwL21jcCJ9
```

**If auth fails:** `rm -rf ~/.mcp-auth` → restart Cursor → reconnect.

---

## Step 3 — Create Linear sandbox (10 min)

In [linear.app](https://linear.app):

### A. Cycle

- Team: your frontend/engineering team (note the **exact team name**)
- Create or use active cycle: **`Workshop Sprint`** (current week)

### B. Issues (create 7)

Copy from `linear-issues-import.csv` or this table:

| Title | Points | Label/Team |
|-------|--------|------------|
| Add tooltip to checkout button | 1 | Frontend |
| Update settings copy | 2 | Frontend |
| Fix login redirect | 3 | Frontend |
| Reports tab performance | 5 | Frontend |
| Add webhook settings UI | 3 | Frontend |
| Dark mode toggle in header | 2 | Frontend |
| Billing invoice export | 5 | Frontend |

### C. Descriptions (paste into each issue)

**Add tooltip to checkout button** (the aha ticket):

```
Workshop demo — maps to src/legacy/CheckoutForm.tsx (~1900 lines).
Tooltip on #checkout-submit. Looks like 1pt; refactor risk is high.
```

**Update settings copy:**

```
Maps to src/features/settings/SettingsCopy.tsx (small, ~22 lines).
```

**Fix login redirect:**

```
Maps to src/features/auth/LoginRedirect.tsx
```

**Reports tab performance:**

```
Maps to src/features/reports/ReportsTab.tsx
```

### D. Placement

- All issues in **Workshop Sprint** (active cycle)
- **Add tooltip** → status **In Progress**
- Use label `Frontend` **or** assign to team named Frontend (match your prompt wording)

### E. IDs

Linear will assign real IDs (e.g. `PSP-42`). Note the **tooltip ticket ID** for the demo reveal.

---

## Step 4 — Run the sprint risk prompt (2 min)

1. Open **Agent** (`Cmd+I` / `Ctrl+I`) — not Chat
2. Ensure project root is `pm-cursor-workshop`
3. Paste from `PROMPTS.md` (Case 2 section)

**If your team isn’t named Frontend**, edit the prompt:

```
...assigned to the [YOUR TEAM NAME] team (or labeled Frontend).
```

4. Wait for Linear MCP tool calls + codebase search
5. **Success looks like:**
   - Top risk #1: tooltip / checkout ticket
   - Cites `src/legacy/CheckoutForm.tsx` and **~1900 lines**
   - PM action: split ticket, senior dev, descope

---

## Step 5 — IRL demo sequence (60-sec reveal)

| Beat | You show |
|------|----------|
| 1 | Linear: tooltip issue = **1 point**, In Progress |
| 2 | Cursor Agent: risk output naming that issue |
| 3 | Editor: `CheckoutForm.tsx` — scroll or status bar line count **1900** |
| 4 | Linear: add comment “Split: tooltip vs checkout refactor epic” |

**Script:**

> “The board said one point. The repo said nineteen hundred lines. We caught it Tuesday, not at Friday standup.”

---

## Step 6 — Workshop screen layout

```
| Linear (issues) | Cursor Agent (prompt + output) | CheckoutForm.tsx |
```

---

## Ground truth (repo — for facilitator)

| File | Lines | Ticket |
|------|-------|--------|
| `src/legacy/CheckoutForm.tsx` | 1900 | Tooltip |
| `src/features/reports/ReportsTab.tsx` | 47 | Reports perf |
| `src/features/auth/LoginRedirect.tsx` | 24 | Login redirect |
| `src/features/settings/SettingsCopy.tsx` | 22 | Settings copy |

If the model doesn’t mention **1900 lines**, reply:

```
Re-search the repo. Quote exact path and line count for checkout/tooltip work.
```

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| No Linear tools in Agent | MCP not connected — redo Step 2 |
| Wrong sprint / empty list | Cycle not active; team name mismatch in prompt |
| Hallucinated files | Add “do not invent paths” line from PROMPTS.md |
| No git history | Run `setup_git_history.sh` |
| Wi-Fi OAuth fail | Use `DRY_RUN_RESULTS.md` Case 2 + backup video script |

---

## Next

- [ ] Linear MCP green
- [ ] 7 issues in Workshop Sprint
- [ ] Dry-run prompt once; screenshot for Slide 4
- [ ] Record 90s backup (`BACKUP_VIDEO_SCRIPT.md`)
