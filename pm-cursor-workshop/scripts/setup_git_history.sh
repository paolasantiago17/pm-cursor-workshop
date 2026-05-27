#!/usr/bin/env bash
# Run locally to create WKT-tagged commits for Case 2 dry-run.
set -euo pipefail
cd "$(dirname "$0")/.."

if [[ ! -d .git ]]; then
  git init
fi

git add feedback.csv README.md .cursor/rules/voc-synthesis.mdc package.json .gitignore scripts/ workshop-materials/ 2>/dev/null || true
git commit -m "chore: workshop foundation — feedback data and VoC rule" 2>/dev/null || true

git add src/features/settings/SettingsCopy.tsx
GIT_AUTHOR_DATE="2026-05-17T10:00:00" GIT_COMMITTER_DATE="2026-05-17T10:00:00" \
  git commit -m "WKT-102: update settings copy strings" 2>/dev/null || true

git add src/features/auth/LoginRedirect.tsx
GIT_AUTHOR_DATE="2026-05-18T14:30:00" GIT_COMMITTER_DATE="2026-05-18T14:30:00" \
  git commit -m "WKT-103: fix login redirect returnTo handling" 2>/dev/null || true

git add src/legacy/CheckoutForm.tsx
GIT_AUTHOR_DATE="2026-05-19T09:15:00" GIT_COMMITTER_DATE="2026-05-19T09:15:00" \
  git commit -m "WKT-104: checkout submit button — tooltip prep" 2>/dev/null || true

git add src/features/reports/ReportsTab.tsx
GIT_AUTHOR_DATE="2026-05-19T16:45:00" GIT_COMMITTER_DATE="2026-05-19T16:45:00" \
  git commit -m "WKT-105: reports tab filter — performance iteration" 2>/dev/null || true

echo "Done. Log:"
git log --oneline -6
