# PM Cursor Workshop

60-minute workshop kit: **Voice of Customer synthesis** (Data Drop & Rule) and **Linear MCP sprint risk** (codebase cross-reference).

## Quick start (Case 1 — 3 steps)

1. Open this folder in **Cursor** (File → Open Folder).
2. Confirm `.cursor/rules/voc-synthesis.mdc` exists (pre-installed).
3. Open **Chat** (`Cmd+L` / `Ctrl+L`) and type:

   ```
   Analyze Feedback
   ```

You should get a markdown table of 3–5 themes from `feedback.csv`.

**Recovery prompts if output is thin:**

- `Re-read the full feedback.csv; do not sample.`
- `Add row count per theme and 2 verbatim quotes per theme.`

## Quick start (Case 2 — Linear MCP)

**Full walkthrough:** [`workshop-materials/CASE2_DO_NOW.md`](workshop-materials/CASE2_DO_NOW.md)

1. Install Linear MCP: Cursor **Settings → MCP** → **Linear** → OAuth ([deeplink](cursor://anysphere.cursor-deeplink/mcp/install?name=Linear&config=eyJ1cmwiOiJodHRwczovL21jcC5saW5lYXIuYXBwL21jcCJ9)).
2. Create **Workshop Sprint** issues in Linear ([`LINEAR_SANDBOX.md`](workshop-materials/LINEAR_SANDBOX.md)).
3. **Agent** (`Cmd+I`) → Case 2 prompt in [`PROMPTS.md`](workshop-materials/PROMPTS.md).
4. Reveal: **1-pt tooltip** ticket vs **`CheckoutForm.tsx` (1900 lines)**.

Optional: `bash scripts/setup_git_history.sh` for WKT git commits.

## Repo layout

```
pm-cursor-workshop/
├── feedback.csv                 # 250 rows GTM feedback (Case 1)
├── .cursor/rules/
│   ├── voc-synthesis.mdc        # Case 1: Analyze Feedback
│   └── sprint-risk.mdc          # Case 2: sprint risk (optional)
├── src/
│   ├── legacy/CheckoutForm.tsx  # ~1900 lines — sprint-risk "aha" file
│   └── features/                # smaller tickets map here
├── workshop-materials/          # slides outline, prompts, email, dry-run
└── scripts/                     # generators (optional to re-run)
```

## Regenerate data (optional)

```bash
python3 scripts/generate_feedback.py
python3 scripts/generate_checkout_legacy.py
```

## License

MIT — workshop use only.
