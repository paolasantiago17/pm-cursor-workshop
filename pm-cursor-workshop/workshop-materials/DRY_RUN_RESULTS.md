# Dry-Run Results (facilitator reference)

Captured from workshop repo on **2026-05-20**. Use for Slide 2 / Slide 4 screenshots after you re-run in Cursor.

---

## Case 1 — `Analyze Feedback` (expected output)

**Prompt:** Chat → `Analyze Feedback`  
**Input:** `feedback.csv` (250 rows)

| Theme | Sentiment (1-10) | Most common pain point | Roadmap recommendation |
|-------|------------------|------------------------|-------------------------|
| Checkout & payments (~80 rows) | 3 | Payment flow failures, spinning pay button, mobile checkout breakage | Prioritize checkout reliability sprint: fix timeout/spinner, add Apple Pay, reduce steps; split legacy `CheckoutForm` refactor from UI polish |
| Onboarding & setup (~54 rows) | 4 | SSO skipped, confusing emails, slow time-to-value | Ship guided admin checklist + fix SSO path in onboarding wizard; align docs with live product |
| Integrations & API (~41 rows) | 5 | Salesforce sync, webhooks, rate limits | Publish webhook events for billing; raise tiered API limits; roadmap Salesforce connector beta |
| Performance & scale (~32 rows) | 4 | Slow dashboards, search lag, EU latency | Instrument p95 for reports/dashboard; cap default query size; EU region perf investigation |
| Pricing & packaging (~19 rows) | 5 | Confusing pricing page, trial surprises, discount pressure | Redesign pricing comparison (seat vs usage); trial reminder emails; enterprise annual invoice path |

**Sample quotes to request in recovery prompt:**

- Checkout: *"Why does the pay button spin forever? Customers think we're down"*
- Onboarding: *"🗣️ First-week churn tied to confusing onboarding emails"*

**Facilitator:** Re-run in Cursor before the session; paste fresh table into Slide 2.

---

## Case 2 — Sprint risk (expected output)

**Prompt:** Agent + Linear MCP — see `PROMPTS.md`  
**Repo facts (ground truth):**

| File | Lines | Ticket |
|------|-------|--------|
| `src/legacy/CheckoutForm.tsx` | 1900 | WKT-104 (tooltip) |
| `src/features/reports/ReportsTab.tsx` | 47 | WKT-105 |
| `src/features/auth/LoginRedirect.tsx` | 24 | WKT-103 |
| `src/features/settings/SettingsCopy.tsx` | 22 | WKT-102 |

**Expected top 2 at-risk (without live Linear):**

### 1. WKT-104 — Add tooltip to checkout button

- **Why risky:** Estimate is 1 point but implementation touches `src/legacy/CheckoutForm.tsx` (~1900 lines) with high coupling; tooltip on `#checkout-submit` is trivial, refactor risk is not.
- **PM action:** Split ticket: (a) tooltip copy 1 pt, (b) checkout modularization epic; assign senior dev to (b).

### 2. WKT-105 — Reports tab performance

- **Why risky:** 5-point perf issue; recent commit activity on reports path; dataset scale called out in feedback.
- **PM action:** Descope to filter-only MVP; defer full perf rewrite to next cycle.

**Facilitator:** After Linear sandbox + MCP connect, run prompt and confirm WKT-104 appears first. Paste into Slide 4.

---

## Dry-run checklist

- [ ] Case 1: New chat → `Analyze Feedback` → table in &lt;60s
- [ ] Case 1: Recovery prompt returns quote counts
- [ ] `bash scripts/setup_git_history.sh` run locally
- [ ] Linear: 6–8 issues in active cycle per `LINEAR_SANDBOX.md`
- [ ] Case 2: Agent prompt returns `CheckoutForm.tsx` + line count
- [ ] Backup video recorded (see `BACKUP_VIDEO_SCRIPT.md`)
